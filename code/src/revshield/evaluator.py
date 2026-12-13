"""Independent evaluator: recomputes metrics from raw evidence with its own logic
(deliberately separate from verifier/metrics code paths) and writes per-case verdicts."""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from .db import Repository
from .schemas import OutputRow

CENT2 = Decimal("0.011")
_TS_RE = re.compile(r"(\d{1,2}):(\d{2})\s*[–-]\s*(\d{1,2}):(\d{2})")


def _recompute(request: dict, ev) -> dict[tuple[str, str], dict]:
    """Own aggregation: latest settled snapshot per delivery, pooled secondary."""
    as_of = request["as_of"]
    by_delivery_out: dict[str, list[dict]] = defaultdict(list)
    for r in ev.outcomes_visible:
        if r["event"] == request["success_event"] and r["stage"] == "outcome":
            by_delivery_out[r["delivery_id"]].append(r)
    by_delivery_sec: dict[str, list[dict]] = defaultdict(list)
    for r in ev.secondary_visible:
        if r["metric"] == request["secondary_metric"]:
            by_delivery_sec[r["delivery_id"]].append(r)

    def latest_settled(rows):
        settled = [r for r in rows if not r["settles_on"] or r["settles_on"] <= as_of]
        if not settled:
            return None
        return max(settled, key=lambda r: (r["reported_on"], r["report_id"]))

    groups: dict[tuple[str, str], dict] = {}
    for d in ev.deliveries:
        key = (d["ad_id"], d["scope_id"])
        g = groups.setdefault(key, {"spend": Decimal("0"), "outcomes": None, "sec_num": 0, "sec_den": 0})
        g["spend"] += Decimal(str(d["spend_usd"]))
        out_row = latest_settled(by_delivery_out.get(d["delivery_id"], []))
        if out_row is not None:
            g["outcomes"] = (g["outcomes"] or 0) + int(out_row["count"])
        sec_row = latest_settled(by_delivery_sec.get(d["delivery_id"], []))
        if sec_row is not None and int(sec_row["denominator"]) > 0:
            g["sec_num"] += int(sec_row["numerator"])
            g["sec_den"] += int(sec_row["denominator"])
    for g in groups.values():
        g["sec_value"] = (Decimal(g["sec_num"]) * 100 / Decimal(g["sec_den"])) if g["sec_den"] > 0 else None
    return groups


def _meets(op: str, value: Decimal, limit: Decimal) -> bool:
    return {"<=": value <= limit, ">=": value >= limit, "<": value < limit,
            ">": value > limit, "==": value == limit, "!=": value != limit}[op]


def evaluate_case(request: dict, row: OutputRow, trace: dict, repo: Repository) -> dict:
    ev = repo.gather_case(request)
    recomputed = _recompute(request, ev)
    as_of = request["as_of"]
    budget = Decimal(str(request["budget_usd"]))
    limit = Decimal(str(request["secondary_limit_pct"]))
    checks: list[dict] = []

    def add(dim, name, ok, detail, warn_only=False):
        checks.append({"dimension": dim, "check": name,
                       "status": "warn" if (warn_only and not ok) else ("pass" if ok else "fail"),
                       "detail": detail})

    # Evidence
    add("evidence", "cutoff_applied", trace.get("as_of") == as_of, f"trace as_of={trace.get('as_of')} request as_of={as_of}")
    tool_names = [c.get("tool", "") for c in trace.get("tool_calls", [])]
    for needed in ("get_brief", "get_scopes_and_limits", "get_performance"):
        add("evidence", f"retrieved_{needed}", needed in tool_names, f"tool calls: {sorted(set(tool_names))}", warn_only=True)
    all_ids = repo.all_evidence_ids() | {request["case_id"]}
    bad_refs = [r.source_id for r in row.evidence_refs if r.source_id not in all_ids]
    add("evidence", "evidence_ids_exist", not bad_refs, f"unknown ids: {bad_refs[:5]}")

    # Reasoning: DM numbers vs independent recompute
    dm_mismatch = []
    for dm in row.decision_metrics:
        key = (dm.ad_variant_id, dm.scope.scope_id)
        g = recomputed.get(key)
        if g is None:
            dm_mismatch.append(f"{key}: no recomputed basis")
            continue
        if dm.spend_usd is not None and abs(dm.spend_usd - g["spend"]) > CENT2:
            dm_mismatch.append(f"{key}: spend {dm.spend_usd} != {g['spend']}")
        if dm.qualifying_outcomes is not None and g["outcomes"] is not None and dm.qualifying_outcomes != g["outcomes"]:
            dm_mismatch.append(f"{key}: outcomes {dm.qualifying_outcomes} != {g['outcomes']}")
        if request["objective"] == "cost_per_outcome" and g["outcomes"]:
            expected = g["spend"] / Decimal(g["outcomes"])
            if dm.primary.value is None or abs(dm.primary.value - expected) > CENT2:
                dm_mismatch.append(f"{key}: primary {dm.primary.value} != {expected}")
    add("reasoning", "metrics_recompute", not dm_mismatch, "; ".join(dm_mismatch[:4]) or "all DM entries match recomputation")

    seg_ranges: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for s in ev.segments:
        if s.get("ad_id"):
            seg_ranges[s["ad_id"]].append((int(s["segment_start_ms"]), int(s["segment_end_ms"])))
    bad_ts = []
    for rec in row.creative_recommendations:
        if rec.reference:
            m = _TS_RE.search(rec.reference)
            if m:
                start = (int(m.group(1)) * 60 + int(m.group(2))) * 1000
                end = (int(m.group(3)) * 60 + int(m.group(4))) * 1000
                pool = seg_ranges.get(rec.ad_variant_id or "", [])
                if not any(start >= s and end <= e for s, e in pool):
                    bad_ts.append(rec.reference)
    add("reasoning", "creative_timestamps_real", not bad_ts, f"outside segment ranges: {bad_ts[:3]}")

    ab_visible = {r["comparison_id"] for r in ev.ab_tests}
    bad_comp = [c.comparison_id for c in row.comparisons
                if (c.status == "analyzed" and c.comparison_id not in ab_visible)
                or (c.status == "proposed" and not c.decision_rule)]
    add("reasoning", "comparisons_grounded", not bad_comp, f"problems: {bad_comp[:3]}")

    # Decision
    total = sum((a.allocation_usd for a in row.allocations), Decimal("0"))
    add("decision", "budget_reconciles", total + row.unallocated_budget_usd == budget,
        f"allocations {total} + unallocated {row.unallocated_budget_usd} vs budget {budget}")
    scope_map = {s["scope_id"]: s for s in ev.scopes}
    per_scope: dict[str, Decimal] = defaultdict(Decimal)
    for a in row.allocations:
        per_scope[a.scope.scope_id] += a.allocation_usd
    cap_bad = []
    for sid, amount in per_scope.items():
        scope = scope_map.get(sid)
        if scope is None or scope.get("eligible") != 1:
            cap_bad.append(f"{sid}: ineligible/unknown")
        elif scope.get("max_spend_usd") is not None and amount > Decimal(str(scope["max_spend_usd"])):
            cap_bad.append(f"{sid}: {amount} > scope cap {scope['max_spend_usd']}")
    for a in row.allocations:
        cap = ev.ad_caps.get((a.scope.scope_id, a.ad_variant_id))
        if cap is not None and a.allocation_usd > cap:
            cap_bad.append(f"{a.ad_variant_id}/{a.scope.scope_id}: {a.allocation_usd} > ad cap {cap}")
    add("decision", "caps_and_eligibility", not cap_bad, "; ".join(cap_bad[:4]) or "within all caps")

    fund_bad = []
    for a in row.allocations:
        key = (a.ad_variant_id, a.scope.scope_id)
        g = recomputed.get(key)
        if g is None:
            fund_bad.append(f"{key}: no basis")
            continue
        if g["outcomes"] is None or g["outcomes"] == 0:
            fund_bad.append(f"{key}: no confirmed outcomes / null primary")
        if g["sec_value"] is None:
            fund_bad.append(f"{key}: secondary unavailable/pending")
        elif not _meets(request["secondary_operator"], g["sec_value"], limit):
            fund_bad.append(f"{key}: secondary {g['sec_value']} misses {request['secondary_operator']} {limit}")
    add("decision", "secondary_gate_and_primary", not fund_bad, "; ".join(fund_bad[:4]) or "all funded pairs pass")

    statuses = [c["status"] for c in checks]
    outcome = "fail" if "fail" in statuses else ("warn" if "warn" in statuses else "pass")
    return {
        "case_id": request["case_id"],
        "verdict": outcome,
        "checks": checks,
        "summary": f"{statuses.count('pass')} pass, {statuses.count('warn')} warn, {statuses.count('fail')} fail",
        "verifier_outcome": trace.get("verifier_outcome", ""),
    }


def write_evaluation_md(verdicts: list[dict], path: Path, title: str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [f"# {title}", "", f"Cases evaluated: {len(verdicts)}", ""]
    for v in verdicts:
        lines.append(f"## {v['case_id']} — {v['verdict'].upper()} ({v['summary']})")
        lines.append("")
        for c in v["checks"]:
            lines.append(f"- [{c['status']}] **{c['dimension']} / {c['check']}**: {c['detail']}")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Independent evaluator over a checkpoint run")
    parser.add_argument("--requests", default="marketing_requests.csv")
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--dataset", default="")
    parser.add_argument("--md", required=True)
    parser.add_argument("--title", default="Evaluation")
    args = parser.parse_args()

    from .config import resolve_dataset_dir

    dataset_dir = Path(args.dataset) if args.dataset else resolve_dataset_dir()
    repo = Repository(dataset_dir, requests_csv=args.requests)
    requests = repo.requests()
    verdicts = []
    for line in Path(args.checkpoint).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        request = requests[record["case_id"]]
        row = OutputRow.model_validate(record["row"])
        verdicts.append(evaluate_case(request, row, record.get("trace", {}), repo))
        print(f"{record['case_id']}: {verdicts[-1]['verdict']} ({verdicts[-1]['summary']})", flush=True)
    write_evaluation_md(verdicts, Path(args.md), args.title)
    print(f"wrote {args.md} verdicts={len(verdicts)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
