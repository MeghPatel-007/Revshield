"""Agent-facing read-only tools. Thin wrappers over Repository + metrics;
every result is compact JSON-ready data with evidence ids attached."""
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from typing import Callable

from .db import CaseEvidence, Repository
from .metrics import compute_metrics, rank_fundable
from .schemas import DecisionMetric, PrimaryMetric
from .verifier import VerifyContext, context_from_evidence


def _num(value):
    if value is None:
        return None
    if isinstance(value, Decimal):
        return int(value) if value == value.to_integral_value() else float(value)
    return value


def _metric_json(m: PrimaryMetric) -> dict:
    return {"name": m.name, "value": _num(m.value), "unit": m.unit, "status": m.status}


class CaseTools:
    def __init__(self, repo: Repository, request: dict):
        self.repo = repo
        self.request = request
        self.evidence: CaseEvidence = repo.gather_case(request)
        self.metrics: list[DecisionMetric] = compute_metrics(request, self.evidence)
        self.verify_ctx: VerifyContext = context_from_evidence(request, self.evidence, self.metrics)
        self.recorder: Callable[[str, dict, object], None] | None = None
        self.media_inspector = None  # MediaInspector, attached by agent.run_case
        # Agent-loop state (set by agent.run_case)
        self.attempts = 0
        self.accepted_plan = None
        self.last_violations: list[str] = []
        self._tool_call_count = 0
        self._inspect_calls = 0

    def _finish(self, name: str, args: dict, result):
        self._tool_call_count += 1
        if self._tool_call_count > 20 and isinstance(result, dict) and "_agent_note" not in result:
            result = {**result, "_agent_note": "Exploration budget exceeded. Stop calling tools and call propose_plan now with evidence gathered."}
        if self.recorder is not None:
            self.recorder(name, args, result)
        return result

    # -- tools ---------------------------------------------------------------
    def get_brief(self) -> dict:
        r = self.request
        result = {
            "case_id": r["case_id"],
            "campaign_id": r.get("campaign_id", ""),
            "objective": r["objective"],
            "success_event": r["success_event"],
            "as_of": r["as_of"],
            "decision_deadline": r.get("decision_deadline", ""),
            "budget_usd": _num(Decimal(str(r["budget_usd"]))),
            "secondary_metric": r["secondary_metric"],
            "secondary_operator": r["secondary_operator"],
            "secondary_limit_pct": _num(Decimal(str(r["secondary_limit_pct"]))),
            "outcome_value_usd": r.get("outcome_value_usd", ""),
            "incentive_cost_usd": r.get("incentive_cost_usd", ""),
            "question": r["question"],
            "brief_excerpt": (self.evidence.brief_text or "")[:1800],
        }
        return self._finish("get_brief", {}, result)

    def get_scopes_and_limits(self) -> dict:
        scopes = []
        for s in self.evidence.scopes:
            scopes.append({
                "scope_id": s["scope_id"], "country": s["country"], "region": s["region"],
                "audience": s["audience"], "platform": s["platform"], "channel": s["channel"],
                "device": s["device"], "os": s["os"], "language": s["language"],
                "age_band": s["age_band"], "eligible": s["eligible"],
                "max_spend_usd": _num(Decimal(str(s["max_spend_usd"]))) if s["max_spend_usd"] is not None else None,
            })
        ad_caps = [
            {"scope_id": scope_id, "ad_variant_id": ad_id, "cap_usd": _num(cap)}
            for (scope_id, ad_id), cap in sorted(self.evidence.ad_caps.items())
        ]
        return self._finish("get_scopes_and_limits", {}, {"scopes": scopes, "ad_caps": ad_caps})

    def _basis_ids(self, ad_id: str, scope_id: str) -> list[str]:
        """Report/delivery ids behind a metric entry, for evidence_refs."""
        as_of = self.request["as_of"]
        success_event = self.request["success_event"]
        sec_name = self.request["secondary_metric"]
        ids: list[str] = [scope_id, ad_id]
        for d in self.evidence.deliveries:
            if d["ad_id"] != ad_id or d["scope_id"] != scope_id:
                continue
            ids.append(d["delivery_id"])
            out_rows = [r for r in self.evidence.outcomes_visible
                        if r["delivery_id"] == d["delivery_id"] and r["event"] == success_event and r["stage"] == "outcome"
                        and (not r["settles_on"] or r["settles_on"] <= as_of)]
            if out_rows:
                ids.append(max(out_rows, key=lambda r: (r["reported_on"], r["report_id"]))["report_id"])
            sec_rows = [r for r in self.evidence.secondary_visible
                        if r["delivery_id"] == d["delivery_id"] and r["metric"] == sec_name
                        and (not r["settles_on"] or r["settles_on"] <= as_of)]
            if sec_rows:
                ids.append(max(sec_rows, key=lambda r: (r["reported_on"], r["report_id"]))["report_id"])
        return sorted(set(ids))

    def get_performance(self) -> dict:
        entries = []
        for m in self.metrics:
            entries.append({
                "ad_variant_id": m.ad_variant_id,
                "scope_id": m.scope.scope_id,
                "spend_usd": _num(m.spend_usd),
                "qualifying_outcomes": m.qualifying_outcomes,
                "primary": _metric_json(m.primary),
                "secondary": {
                    "name": m.secondary.name, "value": _num(m.secondary.value), "unit": m.secondary.unit,
                    "status": m.secondary.status, "operator": m.secondary.operator,
                    "limit": _num(m.secondary.limit), "meets_limit": m.secondary.meets_limit,
                },
                "fundable": m.primary.value is not None and m.primary.status == "confirmed" and m.secondary.status == "confirmed" and m.secondary.meets_limit is True,
                "evidence_ids": self._basis_ids(m.ad_variant_id, m.scope.scope_id),
            })
        ranked = [
            {"ad_variant_id": m.ad_variant_id, "scope_id": m.scope.scope_id, "primary_value": _num(m.primary.value)}
            for m in rank_fundable(self.metrics, self.request["objective"])
        ]
        return self._finish("get_performance", {}, {"decision_metrics": entries, "fundable_ranked": ranked})

    def get_secondary(self) -> dict:
        rows = []
        for m in self.metrics:
            rows.append({
                "ad_variant_id": m.ad_variant_id, "scope_id": m.scope.scope_id,
                "secondary": {
                    "name": m.secondary.name, "value": _num(m.secondary.value), "unit": m.secondary.unit,
                    "status": m.secondary.status, "operator": m.secondary.operator,
                    "limit": _num(m.secondary.limit), "meets_limit": m.secondary.meets_limit,
                },
            })
        return self._finish("get_secondary", {}, {"secondary_metrics": rows})

    def get_funnel(self) -> dict:
        latest: dict[tuple[str, str, str], dict] = {}
        as_of = self.request["as_of"]
        for r in self.evidence.outcomes_visible:
            if r["settles_on"] and r["settles_on"] > as_of:
                continue
            key = (r["delivery_id"], r["event"], r["stage"])
            if key not in latest or (r["reported_on"], r["report_id"]) > (latest[key]["reported_on"], latest[key]["report_id"]):
                latest[key] = r
        del_map = {d["delivery_id"]: d for d in self.evidence.deliveries}
        rows = []
        for (did, event, stage), r in sorted(latest.items()):
            d = del_map.get(did, {})
            rows.append({
                "delivery_id": did, "ad_variant_id": d.get("ad_id"), "scope_id": d.get("scope_id"),
                "event": event, "stage": stage, "count": r["count"],
                "reported_on": r["reported_on"], "report_id": r["report_id"],
            })
        return self._finish("get_funnel", {}, {"funnel": rows})

    def get_ab_tests(self) -> dict:
        del_map = {d["delivery_id"]: d for d in self.evidence.deliveries}
        grouped: dict[str, list[dict]] = defaultdict(list)
        for row in self.evidence.ab_tests:
            d = del_map.get(row["delivery_id"], {})
            grouped[row["comparison_id"]].append({
                "arm_id": row["arm_id"], "delivery_id": row["delivery_id"],
                "ad_variant_id": d.get("ad_id"), "scope_id": d.get("scope_id"),
                "assignment_method": row["assignment_method"],
                "changed_element": row["changed_element"],
                "held_fixed": row["held_fixed"],
                "reported_on": row["reported_on"],
            })
        comparisons = [{"comparison_id": cid, "arms": arms} for cid, arms in sorted(grouped.items())]
        return self._finish("get_ab_tests", {}, {"comparisons": comparisons})

    def get_video_segments(self, ad_variant_id: str | None = None) -> dict:
        rows = []
        for s in self.evidence.segments:
            if ad_variant_id and s.get("ad_id") != ad_variant_id:
                continue
            start_s = int(s["segment_start_ms"]) // 1000
            end_s = int(s["segment_end_ms"]) // 1000
            rows.append({
                "segment_report_id": s["segment_report_id"], "delivery_id": s["delivery_id"],
                "ad_variant_id": s.get("ad_id"),
                "segment_start_ms": s["segment_start_ms"], "segment_end_ms": s["segment_end_ms"],
                "window": f"{start_s // 60:02d}:{start_s % 60:02d}–{end_s // 60:02d}:{end_s % 60:02d}",
                "playbacks_at_start": s["playbacks_at_start"], "playbacks_at_end": s["playbacks_at_end"],
                "cta_clicks": s["cta_clicks"], "reported_on": s["reported_on"],
            })
        return self._finish("get_video_segments", {"ad_variant_id": ad_variant_id}, {"segments": rows})

    def inspect_image(self, ad_variant_id: str) -> dict:
        self._inspect_calls += 1
        if self._inspect_calls > 3:
            result = {"ad_variant_id": ad_variant_id, "error": "inspect budget exhausted (max 3 media inspections); propose_plan now"}
            return self._finish("inspect_image", {"ad_variant_id": ad_variant_id}, result)
        if self.media_inspector is None:
            result = {"ad_variant_id": ad_variant_id, "error": "media inspection unavailable"}
            return self._finish("inspect_image", {"ad_variant_id": ad_variant_id}, result)
        ad_row = self.evidence.ads.get(ad_variant_id) or self.repo.ad_by_id(ad_variant_id)
        if ad_row is None:
            result = {"ad_variant_id": ad_variant_id, "error": "ad not found"}
            return self._finish("inspect_image", {"ad_variant_id": ad_variant_id}, result)
        try:
            result = self.media_inspector.inspect_image(ad_row)
        except Exception as exc:
            result = {"ad_variant_id": ad_variant_id, "error": f"{type(exc).__name__}: {str(exc)[:300]}"}
        return self._finish("inspect_image", {"ad_variant_id": ad_variant_id}, result)

    def inspect_video_segment(self, ad_variant_id: str, segment_report_id: str) -> dict:
        args = {"ad_variant_id": ad_variant_id, "segment_report_id": segment_report_id}
        self._inspect_calls += 1
        if self._inspect_calls > 3:
            return self._finish("inspect_video_segment", args, {**args, "error": "inspect budget exhausted (max 3 media inspections); propose_plan now"})
        if self.media_inspector is None:
            return self._finish("inspect_video_segment", args, {**args, "error": "media inspection unavailable"})
        ad_row = self.evidence.ads.get(ad_variant_id) or self.repo.ad_by_id(ad_variant_id)
        segment = next((s for s in self.evidence.segments
                        if s["segment_report_id"] == segment_report_id and s.get("ad_id") == ad_variant_id), None)
        if ad_row is None or segment is None:
            return self._finish("inspect_video_segment", args, {**args, "error": "ad or segment not found in case evidence"})
        try:
            result = self.media_inspector.inspect_video_segment(ad_row, segment)
        except Exception as exc:
            result = {**args, "error": f"{type(exc).__name__}: {str(exc)[:300]}"}
        return self._finish("inspect_video_segment", args, result)

    def get_peer_comparability(self, ad_variant_id: str) -> dict:
        ad = self.evidence.ads.get(ad_variant_id) or self.repo.ad_by_id(ad_variant_id)
        checks: dict[str, object] = {"ad_variant_id": ad_variant_id}
        if ad is None:
            result = {**checks, "comparable": False, "reason": "ad not found"}
            return self._finish("get_peer_comparability", {"ad_variant_id": ad_variant_id}, result)
        checks["ad_source"] = ad.get("ad_source")
        checks["peer_campaign_id"] = ad.get("campaign_id")
        if ad.get("ad_source") != "peer":
            result = {**checks, "comparable": True, "reason": "client campaign ad, not a peer"}
            return self._finish("get_peer_comparability", {"ad_variant_id": ad_variant_id}, result)
        peer_campaign = ad.get("campaign_id")
        same_goal = any(
            r.get("campaign_id") == peer_campaign and r.get("success_event") == self.request["success_event"]
            for r in self.repo.requests().values()
        )
        case_audiences = {s["audience"] for s in self.evidence.scopes}
        peer_audiences: set[str] = set()
        for d in self.repo.deliveries_by_ad(ad_variant_id):
            for s in self.repo._rows("case_scopes.sqlite", "SELECT audience FROM case_scopes WHERE scope_id = ?", (d["scope_id"],)):
                peer_audiences.add(s["audience"])
        audience_overlap = bool(case_audiences & peer_audiences)
        comparable = bool(same_goal and audience_overlap)
        result = {
            **checks,
            "same_success_event": same_goal,
            "audience_overlap": audience_overlap,
            "comparable": comparable,
            "reason": (
                "goal and audience comparable; window check still required before benchmark use"
                if comparable else "not comparable on goal and/or audience; creative idea only"
            ),
        }
        return self._finish("get_peer_comparability", {"ad_variant_id": ad_variant_id}, result)
