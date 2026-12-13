"""Model-driven tool loop. The model proposes plans; propose_plan runs the
deterministic verifier; at most 3 attempts, then a valid all-unallocated fallback."""
from __future__ import annotations

import hashlib
import json
from decimal import Decimal
from typing import Any

from pydantic_ai import Agent, RunContext
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

from .config import ModelConfig
from .db import Repository
from .schemas import DecisionMetric, EvidenceRef, OutputRow, PlanProposal
from .tools import CaseTools
from .verifier import verify_plan

MAX_ATTEMPTS = 3

SYSTEM_PROMPT = """You are a campaign budget allocation agent. Rules, no exceptions:
- Optimize the case objective exactly: cost_per_outcome minimize, net_value maximize, max_confirmed_outcomes maximize.
- Use ONLY evidence returned by tools (already filtered to the case as_of cutoff). Pending evidence never counts as performance.
- Fund only placements flagged fundable in get_performance: confirmed primary value present (null is NEVER zero and never best) and confirmed secondary meets_limit=true. Pending/unavailable secondary means no funding.
- Allocation: greedy fill in fundable_ranked order; each allocation = min(remaining budget, scope max_spend_usd if set, ad cap if set). Leftover stays unallocated_budget_usd. Never exceed budget or any cap. Only eligible scopes.
- decision_metrics in your plan must include EVERY get_performance entry, copying numbers exactly (spend_usd, qualifying_outcomes, primary, secondary) for funded and unfunded pairs alike. JSON null for pending/unavailable values, numeric 0 only for confirmed zero counts.
- evidence_refs: cite case_id plus the evidence_ids listed per funded pair and any source behind creative/comparison claims. Every source_id must exist.
- comparisons: analyzed only from get_ab_tests with recomputed arm numbers; single-element credit only when one element varied and audience/placement/offer held fixed. proposed needs decision_rule; cost fields only with available_for_test_usd = budget - allocations.
- creative_recommendations only with exact cited detail (segment window bounds from get_video_segments or exact copy/image detail from tools). Empty list is valid.
- Call get_funnel, get_ab_tests, get_video_segments, get_peer_comparability, inspect_image, inspect_video_segment ONLY when the question needs them. Start with get_brief, get_scopes_and_limits, get_performance. Inspect at most 2 media items unless the question explicitly depends on more.
- Finish by calling propose_plan. If REJECTED, fix every listed violation and resubmit. Max 3 attempts."""


class TraceRecorder:
    def __init__(self):
        self.calls: list[dict] = []

    def __call__(self, name: str, args: dict, result: Any) -> None:
        try:
            blob = json.dumps(result, sort_keys=True, default=str)
        except Exception:
            blob = repr(result)
        self.calls.append({
            "tool": name,
            "args": args,
            "result_hash": hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16],
        })


def build_agent(model_config: ModelConfig, model_name: str | None = None) -> Agent:
    provider = OpenAIProvider(base_url=model_config.base_url, api_key=model_config.api_key)
    model = OpenAIChatModel(model_name or model_config.agent_model, provider=provider)
    try:
        agent: Agent = Agent(model, deps_type=CaseTools, system_prompt=SYSTEM_PROMPT,
                             model_settings={"max_tokens": 16384, "timeout": 300})
    except Exception:
        agent = Agent(model, deps_type=CaseTools, system_prompt=SYSTEM_PROMPT)

    @agent.tool
    def get_brief(ctx: RunContext[CaseTools]) -> dict:
        """Client brief, request fields, objective, budget, cutoff, secondary rule."""
        return ctx.deps.get_brief()

    @agent.tool
    def get_scopes_and_limits(ctx: RunContext[CaseTools]) -> dict:
        """Case scopes with eligibility/caps and applicable per-ad caps."""
        return ctx.deps.get_scopes_and_limits()

    @agent.tool
    def get_performance(ctx: RunContext[CaseTools]) -> dict:
        """Precomputed decision metrics per (ad, scope) with fundable flags, ranked order, evidence ids."""
        return ctx.deps.get_performance()

    @agent.tool
    def get_secondary(ctx: RunContext[CaseTools]) -> dict:
        """Secondary metric values, limit checks, and statuses per (ad, scope)."""
        return ctx.deps.get_secondary()

    @agent.tool
    def get_funnel(ctx: RunContext[CaseTools]) -> dict:
        """Latest settled funnel/outcome counts per delivery."""
        return ctx.deps.get_funnel()

    @agent.tool
    def get_ab_tests(ctx: RunContext[CaseTools]) -> dict:
        """Completed comparisons visible at cutoff, grouped by comparison with arm deliveries."""
        return ctx.deps.get_ab_tests()

    @agent.tool
    def get_video_segments(ctx: RunContext[CaseTools], ad_variant_id: str | None = None) -> dict:
        """Video segment ranges and engagement for case deliveries, optionally filtered by ad."""
        return ctx.deps.get_video_segments(ad_variant_id)

    @agent.tool
    def get_peer_comparability(ctx: RunContext[CaseTools], ad_variant_id: str) -> dict:
        """Coded comparability check (goal, audience) for a peer ad."""
        return ctx.deps.get_peer_comparability(ad_variant_id)

    @agent.tool
    def inspect_image(ctx: RunContext[CaseTools], ad_variant_id: str) -> dict:
        """Inspect an ad image with the vision model (cached by content hash). Use when image detail could change the decision."""
        return ctx.deps.inspect_image(ad_variant_id)

    @agent.tool
    def inspect_video_segment(ctx: RunContext[CaseTools], ad_variant_id: str, segment_report_id: str) -> dict:
        """Inspect one video segment frame (exact timestamp from segment range) with the vision model (cached)."""
        return ctx.deps.inspect_video_segment(ad_variant_id, segment_report_id)

    @agent.tool(retries=3)
    def propose_plan(ctx: RunContext[CaseTools], plan: PlanProposal) -> str:
        """Submit the full campaign plan for deterministic verification. Fix violations and resubmit (max 3 attempts)."""
        tools = ctx.deps
        tools.attempts += 1
        violations = verify_plan(tools.request, plan, tools.verify_ctx)
        tools.last_violations = violations
        if tools.recorder is not None:
            tools.recorder("propose_plan", {"attempt": tools.attempts, "accepted": not violations,
                                            "violations": violations}, {"accepted": not violations})
        if not violations:
            tools.accepted_plan = plan
            return "ACCEPTED: plan satisfies budget, caps, eligibility, secondary gate, null-primary rule, and citations. Stop calling tools."
        listing = "\n".join(f"- {v}" for v in violations)
        if tools.attempts >= MAX_ATTEMPTS:
            return f"REJECTED final attempt {tools.attempts}/{MAX_ATTEMPTS}. Violations:\n{listing}\nNo attempts left."
        return f"REJECTED attempt {tools.attempts}/{MAX_ATTEMPTS}. Fix every violation and resubmit via propose_plan:\n{listing}"

    return agent


def _usage_dict(result) -> dict:
    usage = getattr(result, "usage", None)
    if callable(usage):
        try:
            usage = usage()
        except Exception:
            usage = None
    if usage is None:
        return {}
    out = {}
    for key in ("requests", "input_tokens", "output_tokens", "tool_calls", "total_tokens"):
        val = getattr(usage, key, None)
        if val is not None:
            out[key] = int(val)
    return out


def _fallback_row(tools: CaseTools, reason: str) -> OutputRow:
    request = tools.request
    evidence: list[EvidenceRef] = [EvidenceRef(source_id=request["case_id"], detail=f"budget USD {request['budget_usd']} at cutoff {request['as_of']}")]
    for scope in tools.evidence.scopes:
        evidence.append(EvidenceRef(source_id=scope["scope_id"], detail=f"case scope {scope['region']} eligible={scope['eligible']}"))
    return OutputRow(
        case_id=request["case_id"],
        allocations=[],
        unallocated_budget_usd=Decimal(str(request["budget_usd"])),
        decision_metrics=list(tools.metrics),
        creative_recommendations=[],
        comparisons=[],
        evidence_refs=evidence[:60],
        rationale=f"No plan passed verification ({reason}). Full budget left unallocated; fund only when confirmed evidence passes caps and the secondary limit. Metrics show confirmed and pending status at cutoff.",
    )


def run_case(repo: Repository, request: dict, model_config: ModelConfig, agent: Agent | None = None) -> tuple[OutputRow, dict]:
    from pathlib import Path

    from .media import MediaInspector

    tools = CaseTools(repo, request)
    recorder = TraceRecorder()
    tools.recorder = recorder
    cache_dir = Path(__file__).resolve().parent.parent.parent / "runs" / "media-cache"
    tools.media_inspector = MediaInspector(
        repo.dir, cache_dir, model_config.vision_model, model_config.base_url, model_config.api_key,
        vision_chain=[model_config.vision_model] + [m for m in model_config.chain if m != model_config.vision_model],
    )
    # Fresh agent per case/model: a shared Agent binds asyncio primitives to the first
    # event loop/thread and fails everywhere else ("bound to a different event loop").
    prompt = (
        f"Plan case {request['case_id']} (campaign {request.get('campaign_id','')}). "
        f"Objective {request['objective']}, budget USD {request['budget_usd']}, cutoff {request['as_of']}. "
        f"Question: {request['question']} "
        "Call get_brief, get_scopes_and_limits, and get_performance first. "
        "Then submit exactly one propose_plan per attempt until ACCEPTED (max 3 attempts)."
    )
    usage: dict = {"requests": 0, "input_tokens": 0, "output_tokens": 0, "tool_calls": 0, "total_tokens": 0}
    error: str | None = None
    import time

    def _retriable(message: str) -> bool:
        markers = ("429", "RateLimit", "Too Many Requests", "503", "500", "502", "504",
                   "Overloaded", "Timeout", "timed out", "DEGRADED", "UnexpectedModelBehavior")
        return any(s in message for s in markers)

    model_attempts: list[dict] = []
    served_model = model_config.chain[0]
    total_propose_attempts = 0
    for chain_index, model_name in enumerate(model_config.chain):
        if tools.accepted_plan is not None:
            break
        if usage["requests"] >= model_config.per_case_request_cap:
            error = f"per-case request cap {model_config.per_case_request_cap} reached"
            break
        served_model = model_name
        tools.attempts = 0
        chain_agent = build_agent(model_config, model_name=model_name)
        try:
            result = chain_agent.run_sync(prompt, deps=tools)
        except Exception as exc:
            error = f"{type(exc).__name__}: {str(exc)[:300]}"
            total_propose_attempts += tools.attempts
            model_attempts.append({"model": model_name, "outcome": "error", "error": error,
                                   "propose_attempts": tools.attempts})
            if _retriable(error) and chain_index < len(model_config.chain) - 1:
                time.sleep(10 * (2 ** chain_index))
                continue
            break
        attempt_usage = _usage_dict(result)
        for key in usage:
            usage[key] += int(attempt_usage.get(key, 0) or 0)
        total_propose_attempts += tools.attempts
        output_text = str(getattr(result, "output", "") or "")
        if tools.accepted_plan is not None:
            model_attempts.append({"model": model_name, "outcome": "accepted", "error": None,
                                   "propose_attempts": tools.attempts, "usage": attempt_usage})
            error = None
            break
        outcome_kind = "empty_response" if not output_text.strip() else "no_accepted_plan"
        model_attempts.append({"model": model_name, "outcome": outcome_kind, "error": None,
                               "propose_attempts": tools.attempts, "usage": attempt_usage})
        error = f"{outcome_kind} from {model_name}"
        # Empty/malformed/finished-without-plan responses step down to the next model.
        continue

    if tools.accepted_plan is not None:
        plan: PlanProposal = tools.accepted_plan
        row = OutputRow(
            case_id=request["case_id"],
            allocations=plan.allocations,
            unallocated_budget_usd=plan.unallocated_budget_usd,
            decision_metrics=plan.decision_metrics,
            creative_recommendations=plan.creative_recommendations,
            comparisons=plan.comparisons,
            evidence_refs=plan.evidence_refs,
            rationale=plan.rationale,
        )
        outcome = "accepted"
    else:
        reason = error or f"{total_propose_attempts} rejected attempts"
        row = _fallback_row(tools, reason)
        outcome = "fallback"

    trace = {
        "case_id": request["case_id"],
        "as_of": request["as_of"],
        "campaign_id": request.get("campaign_id", ""),
        "model": served_model,
        "model_attempts": model_attempts,
        "tool_calls": recorder.calls,
        "attempts": total_propose_attempts,
        "last_violations": tools.last_violations,
        "verifier_outcome": outcome,
        "error": error,
        "usage": usage,
        "vision_calls": getattr(tools.media_inspector, "usage_log", []),
        "scopes_touched": sorted({s["scope_id"] for s in tools.evidence.scopes}),
    }
    return row, trace
