"""Deterministic plan verifier. The model can never ship a plan this rejects."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from decimal import Decimal

from .db import CaseEvidence
from .metrics import q2
from .schemas import DecisionMetric, PlanProposal

_TS_RE = re.compile(r"(\d{1,2}):(\d{2})\s*[–-]\s*(\d{1,2}):(\d{2})")
TOL = Decimal("0.01")


@dataclass
class VerifyContext:
    budget_usd: Decimal
    scopes: dict[str, dict] = field(default_factory=dict)
    ad_caps: dict[tuple[str, str], Decimal] = field(default_factory=dict)
    metrics: dict[tuple[str, str], DecisionMetric] = field(default_factory=dict)
    evidence_ids: set[str] = field(default_factory=set)
    segments_by_ad: dict[str, list[tuple[int, int]]] = field(default_factory=dict)


def context_from_evidence(request: dict, ev: CaseEvidence, metrics: list[DecisionMetric]) -> VerifyContext:
    segments_by_ad: dict[str, list[tuple[int, int]]] = {}
    for row in ev.segments:
        ad_id = row.get("ad_id")
        if ad_id:
            segments_by_ad.setdefault(ad_id, []).append((int(row["segment_start_ms"]), int(row["segment_end_ms"])))
    return VerifyContext(
        budget_usd=Decimal(str(request["budget_usd"])),
        scopes={s["scope_id"]: s for s in ev.scopes},
        ad_caps=dict(ev.ad_caps),
        metrics={(m.ad_variant_id, m.scope.scope_id): m for m in metrics},
        evidence_ids=set(ev.evidence_ids),
        segments_by_ad=segments_by_ad,
    )


def _close(a: Decimal | None, b: Decimal | None) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= TOL


def _timestamp_ok(reference: str, ad_id: str | None, ctx: VerifyContext) -> bool:
    m = _TS_RE.search(reference)
    if not m:
        return True  # free-text reference (image detail / copy line); existence checked via source_id
    start_ms = (int(m.group(1)) * 60 + int(m.group(2))) * 1000
    end_ms = (int(m.group(3)) * 60 + int(m.group(4))) * 1000
    pools: list[list[tuple[int, int]]] = []
    if ad_id and ad_id in ctx.segments_by_ad:
        pools = [ctx.segments_by_ad[ad_id]]
    else:
        pools = list(ctx.segments_by_ad.values())
    return any(start_ms >= s and end_ms <= e for pool in pools for (s, e) in pool)


def verify_plan(request: dict, plan: PlanProposal, ctx: VerifyContext) -> list[str]:
    """Returns violation strings; empty list means accepted."""
    violations: list[str] = []
    budget = ctx.budget_usd

    total = sum((a.allocation_usd for a in plan.allocations), Decimal("0"))
    if q2(total + plan.unallocated_budget_usd) != q2(budget):
        violations.append(f"budget reconciliation: allocations {total} + unallocated {plan.unallocated_budget_usd} != budget {budget}")
    if plan.unallocated_budget_usd < 0:
        violations.append("unallocated_budget_usd is negative")

    seen_pairs: set[tuple[str, str]] = set()
    per_scope: dict[str, Decimal] = {}
    for alloc in plan.allocations:
        pair = (alloc.ad_variant_id, alloc.scope.scope_id)
        if pair in seen_pairs:
            violations.append(f"duplicate allocation for {pair}")
        seen_pairs.add(pair)
        if alloc.allocation_usd <= 0:
            violations.append(f"non-positive allocation {alloc.allocation_usd} for {pair}")
        per_scope[alloc.scope.scope_id] = per_scope.get(alloc.scope.scope_id, Decimal("0")) + alloc.allocation_usd

    for scope_id, amount in per_scope.items():
        scope = ctx.scopes.get(scope_id)
        if scope is None:
            violations.append(f"funded scope {scope_id} is not a case scope")
            continue
        if scope.get("eligible") != 1:
            violations.append(f"funded scope {scope_id} is not eligible")
        cap = scope.get("max_spend_usd")
        if cap is not None and amount > Decimal(str(cap)):
            violations.append(f"scope {scope_id} allocation {amount} exceeds scope cap {cap}")

    for alloc in plan.allocations:
        pair = (alloc.ad_variant_id, alloc.scope.scope_id)
        ad_cap = ctx.ad_caps.get((alloc.scope.scope_id, alloc.ad_variant_id))
        if ad_cap is not None and alloc.allocation_usd > ad_cap:
            violations.append(f"allocation {alloc.allocation_usd} for {pair} exceeds ad cap {ad_cap}")
        entry = ctx.metrics.get(pair)
        if entry is None:
            violations.append(f"funded pair {pair} has no computable decision metrics")
            continue
        if entry.primary.value is None:
            violations.append(f"funded pair {pair} has null primary value (never fundable)")
        if entry.secondary.status != "confirmed" or entry.secondary.meets_limit is not True:
            violations.append(
                f"funded pair {pair} secondary gate: status={entry.secondary.status} meets_limit={entry.secondary.meets_limit}"
            )

    plan_metrics = {(d.ad_variant_id, d.scope.scope_id): d for d in plan.decision_metrics}
    for alloc in plan.allocations:
        pair = (alloc.ad_variant_id, alloc.scope.scope_id)
        if pair not in plan_metrics:
            violations.append(f"funded pair {pair} missing from decision_metrics")
    for pair, entry in plan_metrics.items():
        recomputed = ctx.metrics.get(pair)
        if recomputed is None:
            violations.append(f"decision_metrics pair {pair} not in evidence")
            continue
        if not _close(entry.primary.value, recomputed.primary.value):
            violations.append(f"decision_metrics {pair} primary {entry.primary.value} != recomputed {recomputed.primary.value}")
        if not _close(entry.secondary.value, recomputed.secondary.value):
            violations.append(f"decision_metrics {pair} secondary {entry.secondary.value} != recomputed {recomputed.secondary.value}")
        if entry.secondary.meets_limit != recomputed.secondary.meets_limit:
            violations.append(f"decision_metrics {pair} meets_limit {entry.secondary.meets_limit} != recomputed {recomputed.secondary.meets_limit}")
        if entry.qualifying_outcomes is not None and recomputed.qualifying_outcomes is not None and entry.qualifying_outcomes != recomputed.qualifying_outcomes:
            violations.append(f"decision_metrics {pair} qualifying_outcomes {entry.qualifying_outcomes} != recomputed {recomputed.qualifying_outcomes}")

    for ref in plan.evidence_refs:
        if ref.source_id not in ctx.evidence_ids:
            violations.append(f"evidence source_id {ref.source_id} does not exist")
        if not ref.detail.strip():
            violations.append(f"evidence {ref.source_id} has empty detail")

    for rec in plan.creative_recommendations:
        if rec.source_id is not None and rec.source_id not in ctx.evidence_ids:
            violations.append(f"creative recommendation source_id {rec.source_id} does not exist")
        if rec.reference and not _timestamp_ok(rec.reference, rec.ad_variant_id, ctx):
            violations.append(f"creative reference {rec.reference!r} for {rec.ad_variant_id} outside real segment ranges")

    for comp in plan.comparisons:
        if comp.status == "analyzed":
            if comp.comparison_id is None or comp.comparison_id not in ctx.evidence_ids:
                violations.append(f"analyzed comparison_id {comp.comparison_id} does not exist")
        if comp.estimated_cost_usd is not None or comp.available_for_test_usd is not None:
            expected_available = budget - total
            if comp.available_for_test_usd is None or q2(comp.available_for_test_usd) != q2(expected_available):
                violations.append(f"comparison available_for_test_usd {comp.available_for_test_usd} != budget-allocations {expected_available}")
            if comp.estimated_cost_usd is not None and comp.fits_budget is not None:
                if comp.fits_budget != (comp.estimated_cost_usd <= expected_available):
                    violations.append("comparison fits_budget inconsistent with estimated_cost_usd and available_for_test_usd")

    if not plan.rationale.strip():
        violations.append("rationale is empty")
    return violations
