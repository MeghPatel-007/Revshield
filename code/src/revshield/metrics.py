"""Deterministic metric computation from case evidence.

Rules locked in grilling Round 2:
- Qualifying outcomes: outcome-stage rows matching request success_event; latest settled
  snapshot per delivery wins (never summed across snapshots).
- Confirmed requires reported_on <= as_of and settled (settles_on empty or <= as_of).
- cost_per_outcome = spend / confirmed outcomes; zero outcomes -> value null.
- max_confirmed_outcomes = confirmed outcome count.
- net_value = outcomes * unit_value - spend.
- Secondary: pooled latest settled numerator/denominator per (ad, scope); operator compared
  on the unrounded percentage.
"""
from __future__ import annotations

import re
from collections import defaultdict
from decimal import ROUND_HALF_EVEN, Decimal

from .db import CaseEvidence
from .schemas import DecisionMetric, PrimaryMetric, ScopeRef, SecondaryMetric

CENT = Decimal("0.01")


def q2(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_EVEN)


def _dec(value) -> Decimal:
    return Decimal(str(value))


def _settled(row: dict, as_of: str) -> bool:
    settles = row.get("settles_on")
    return not settles or settles <= as_of


def resolve_unit_values(request: dict) -> dict[str, Decimal]:
    """Per-ad unit values stated in question text, e.g. '$22 per qualifying unit for ad_09 and $25 for ad_11'."""
    values: dict[str, Decimal] = {}
    question = request.get("question", "") or ""
    for amount, ad_id in re.findall(r"\$(\d+(?:\.\d+)?)\s+(?:per qualifying unit\s+)?for\s+(ad_\d+)", question):
        values[ad_id] = Decimal(amount)
    for ad_id, amount in re.findall(r"(ad_\d+)\D{0,40}?\$(\d+(?:\.\d+)?)", question):
        values.setdefault(ad_id, Decimal(amount))
    return values


def _unit_value(request: dict, ad_id: str, per_ad: dict[str, Decimal]) -> Decimal | None:
    if ad_id in per_ad:
        return per_ad[ad_id]
    raw = (request.get("outcome_value_usd") or "").strip()
    if raw:
        return Decimal(raw)
    return None


def _outcome_for_delivery(rows: list[dict], pending_rows: list[dict], as_of: str) -> tuple[int | None, bool]:
    """Returns (confirmed_count_or_None, has_pending_evidence)."""
    visible = [r for r in rows if r["reported_on"] <= as_of]
    settled = [r for r in visible if _settled(r, as_of)]
    has_pending = bool(pending_rows) or any(not _settled(r, as_of) for r in visible)
    if settled:
        latest = max(settled, key=lambda r: (r["reported_on"], r["report_id"]))
        return int(latest["count"]), has_pending
    return None, has_pending


def _secondary_for_delivery(rows: list[dict], pending_rows: list[dict], as_of: str) -> tuple[tuple[int, int] | None, bool]:
    """Returns ((numerator, denominator)_or_None, has_pending_evidence) from latest settled row."""
    visible = [r for r in rows if r["reported_on"] <= as_of]
    settled = [r for r in visible if _settled(r, as_of)]
    has_pending = bool(pending_rows) or any(not _settled(r, as_of) for r in visible)
    if settled:
        latest = max(settled, key=lambda r: (r["reported_on"], r["report_id"]))
        return (int(latest["numerator"]), int(latest["denominator"])), has_pending
    return None, has_pending


def _meets(operator: str, value: Decimal, limit: Decimal) -> bool:
    if operator == "<=":
        return value <= limit
    if operator == ">=":
        return value >= limit
    if operator == "<":
        return value < limit
    if operator == ">":
        return value > limit
    if operator == "==":
        return value == limit
    if operator == "!=":
        return value != limit
    raise ValueError(f"unknown operator {operator!r}")


def compute_metrics(request: dict, ev: CaseEvidence) -> list[DecisionMetric]:
    """One DecisionMetric per (ad_variant, scope) with deliveries visible at cutoff."""
    as_of = request["as_of"]
    objective = request["objective"]
    success_event = request["success_event"]
    sec_name = request["secondary_metric"]
    sec_operator = request["secondary_operator"]
    sec_limit = _dec(request["secondary_limit_pct"])
    per_ad_units = resolve_unit_values(request)

    outcomes_by_delivery: dict[str, list[dict]] = defaultdict(list)
    outcomes_pending_by_delivery: dict[str, list[dict]] = defaultdict(list)
    for row in ev.outcomes_visible:
        if row["event"] == success_event and row["stage"] == "outcome":
            outcomes_by_delivery[row["delivery_id"]].append(row)
    for row in ev.outcomes_pending:
        if row["event"] == success_event:
            outcomes_pending_by_delivery[row["delivery_id"]].append(row)

    secondary_by_delivery: dict[str, list[dict]] = defaultdict(list)
    secondary_pending_by_delivery: dict[str, list[dict]] = defaultdict(list)
    for row in ev.secondary_visible:
        if row["metric"] == sec_name:
            secondary_by_delivery[row["delivery_id"]].append(row)
    for row in ev.secondary_pending:
        if row["metric"] == sec_name:
            secondary_pending_by_delivery[row["delivery_id"]].append(row)

    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for delivery in ev.deliveries:
        groups[(delivery["ad_id"], delivery["scope_id"])].append(delivery)

    results: list[DecisionMetric] = []
    for (ad_id, scope_id), deliveries in sorted(groups.items()):
        spend = sum((_dec(d["spend_usd"]) for d in deliveries), Decimal("0"))

        confirmed_total: int | None = None
        any_confirmed = False
        any_pending = False
        for d in deliveries:
            count, pending = _outcome_for_delivery(
                outcomes_by_delivery.get(d["delivery_id"], []),
                outcomes_pending_by_delivery.get(d["delivery_id"], []),
                as_of,
            )
            if count is not None:
                any_confirmed = True
                confirmed_total = (confirmed_total or 0) + count
            any_pending = any_pending or pending

        # Primary metric
        if objective == "cost_per_outcome":
            primary_name, unit = "cost_per_outcome", "USD"
            if confirmed_total is None:
                p_value, p_status = None, ("pending" if any_pending else "unavailable")
            elif confirmed_total == 0:
                p_value, p_status = None, "confirmed"
            else:
                p_value, p_status = q2(spend / Decimal(confirmed_total)), "confirmed"
        elif objective == "max_confirmed_outcomes":
            primary_name, unit = "max_confirmed_outcomes", "count"
            if confirmed_total is None:
                p_value, p_status = None, ("pending" if any_pending else "unavailable")
            else:
                p_value, p_status = Decimal(confirmed_total), "confirmed"
        elif objective == "net_value":
            primary_name, unit = "net_value", "USD"
            unit_value = _unit_value(request, ad_id, per_ad_units)
            if confirmed_total is None or unit_value is None:
                p_value = None
                p_status = "pending" if (confirmed_total is None and any_pending) else "unavailable"
            else:
                p_value, p_status = q2(Decimal(confirmed_total) * unit_value - spend), "confirmed"
        else:
            raise ValueError(f"unknown objective {objective!r}")

        # Secondary metric (pooled across deliveries in the group)
        num = den = 0
        sec_confirmed = False
        sec_pending = False
        for d in deliveries:
            pair, pending = _secondary_for_delivery(
                secondary_by_delivery.get(d["delivery_id"], []),
                secondary_pending_by_delivery.get(d["delivery_id"], []),
                as_of,
            )
            if pair is not None and pair[1] > 0:
                sec_confirmed = True
                num += pair[0]
                den += pair[1]
            sec_pending = sec_pending or pending

        if sec_confirmed and den > 0:
            raw_pct = Decimal(num) * Decimal(100) / Decimal(den)
            s_value: Decimal | None = q2(raw_pct)
            s_status = "partial_window" if sec_pending else "confirmed"
            s_meets: bool | None = _meets(sec_operator, raw_pct, sec_limit)
        elif sec_pending:
            s_value, s_status, s_meets = None, "pending", None
        else:
            s_value, s_status, s_meets = None, "unavailable", None

        results.append(DecisionMetric(
            ad_variant_id=ad_id,
            scope=ScopeRef(scope_id=scope_id),
            spend_usd=q2(spend),
            qualifying_outcomes=confirmed_total,
            primary=PrimaryMetric(name=primary_name, value=p_value, unit=unit, status=p_status),
            secondary=SecondaryMetric(
                name=sec_name, value=s_value, unit="percent", status=s_status,
                operator=sec_operator, limit=sec_limit, meets_limit=s_meets,
            ),
        ))
    return results


def is_fundable(entry: DecisionMetric) -> bool:
    """Hard funding gate: confirmed primary value present (null never ranks) and confirmed secondary pass."""
    return (
        entry.primary.value is not None
        and entry.primary.status == "confirmed"
        and entry.secondary.status == "confirmed"
        and entry.secondary.meets_limit is True
    )


def rank_fundable(entries: list[DecisionMetric], objective: str) -> list[DecisionMetric]:
    """Greedy order for fundable placements. Null primaries are excluded by is_fundable, never ranked as zero."""
    fundable = [e for e in entries if is_fundable(e)]
    if objective == "cost_per_outcome":
        return sorted(fundable, key=lambda e: (e.primary.value, e.spend_usd or Decimal(0)))
    if objective == "net_value":
        return sorted(fundable, key=lambda e: (-(e.primary.value or Decimal(0)), e.spend_usd or Decimal(0)))
    if objective == "max_confirmed_outcomes":
        return sorted(fundable, key=lambda e: (-(e.primary.value or Decimal(0)), e.spend_usd or Decimal(0)))
    raise ValueError(f"unknown objective {objective!r}")
