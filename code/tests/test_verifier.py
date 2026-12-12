"""Constructed verifier cases (Phase 1 exit criterion)."""
from decimal import Decimal

from revshield.schemas import (
    Allocation,
    Comparison,
    CreativeRecommendation,
    DecisionMetric,
    EvidenceRef,
    PlanProposal,
    PrimaryMetric,
    ScopeRef,
    SecondaryMetric,
)
from revshield.verifier import VerifyContext, verify_plan

REQUEST = {
    "case_id": "case_01", "budget_usd": "180", "as_of": "2026-06-05",
    "objective": "cost_per_outcome",
}


def entry(ad, scope, primary, sec_value, meets, status="confirmed"):
    return DecisionMetric(
        ad_variant_id=ad, scope=ScopeRef(scope_id=scope), spend_usd=Decimal("72"),
        qualifying_outcomes=12,
        primary=PrimaryMetric(name="cost_per_outcome", value=primary, unit="USD", status="confirmed" if primary is not None else "confirmed"),
        secondary=SecondaryMetric(name="seven_day_uninstall_rate", value=sec_value, unit="percent", status=status, operator="<=", limit=Decimal("10"), meets_limit=meets),
    )


def ctx():
    metrics = {
        ("ad_12", "scope_110"): entry("ad_12", "scope_110", Decimal("9"), Decimal("4"), True),
        ("ad_13", "scope_110"): entry("ad_13", "scope_110", Decimal("6"), Decimal("12"), False),
        ("ad_13", "scope_29"): entry("ad_13", "scope_29", Decimal("5"), Decimal("5"), True),
        ("ad_14", "scope_29"): entry("ad_14", "scope_29", None, Decimal("5"), True),
    }
    return VerifyContext(
        budget_usd=Decimal("180"),
        scopes={
            "scope_110": {"scope_id": "scope_110", "eligible": 1, "max_spend_usd": 70.0},
            "scope_29": {"scope_id": "scope_29", "eligible": 1, "max_spend_usd": 110.0},
            "scope_99": {"scope_id": "scope_99", "eligible": 0, "max_spend_usd": 50.0},
        },
        ad_caps={("scope_110", "ad_12"): Decimal("55")},
        metrics=metrics,
        evidence_ids={"case_01", "scope_110", "scope_29", "ad_12", "ad_13", "ab-test_01", "video-segment_02", "arm_01", "arm_02"},
        segments_by_ad={"ad_13": [(0, 3000), (3000, 4000), (4000, 9000)]},
    )


def valid_plan(c: VerifyContext) -> PlanProposal:
    return PlanProposal(
        allocations=[
            Allocation(ad_variant_id="ad_12", scope=ScopeRef(scope_id="scope_110"), allocation_usd=Decimal("55")),
            Allocation(ad_variant_id="ad_13", scope=ScopeRef(scope_id="scope_29"), allocation_usd=Decimal("110")),
        ],
        unallocated_budget_usd=Decimal("15"),
        decision_metrics=[c.metrics[("ad_12", "scope_110")], c.metrics[("ad_13", "scope_29")]],
        creative_recommendations=[CreativeRecommendation(
            ad_variant_id="ad_13", element="video opening", proposed_change="Open with phone shot.",
            reference="00:03–00:04", source_id="video-segment_02")],
        comparisons=[Comparison(
            status="analyzed", comparison_id="ab-test_01", arms=["arm_01", "arm_02"],
            varied=["video attached versus text only"], held_fixed=["copy", "audience"],
            finding="Text passed the uninstall limit.")],
        evidence_refs=[EvidenceRef(source_id="case_01", detail="$180 remaining")],
        rationale="Use Boston text; video misses the uninstall limit.",
    )


def test_valid_plan_accepted():
    c = ctx()
    assert verify_plan(REQUEST, valid_plan(c), c) == []


def test_over_budget_rejected():
    c = ctx()
    plan = valid_plan(c)
    plan.allocations[1] = Allocation(ad_variant_id="ad_13", scope=ScopeRef(scope_id="scope_29"), allocation_usd=Decimal("120"))
    violations = verify_plan(REQUEST, plan, c)
    assert any("reconciliation" in v for v in violations)


def test_scope_cap_rejected():
    c = ctx()
    plan = valid_plan(c)
    plan.allocations[0] = Allocation(ad_variant_id="ad_12", scope=ScopeRef(scope_id="scope_110"), allocation_usd=Decimal("71"))
    plan.unallocated_budget_usd = Decimal("-1") + Decimal("15") - Decimal("16") + Decimal("15")
    plan.unallocated_budget_usd = Decimal("180") - Decimal("71") - Decimal("110")
    violations = verify_plan(REQUEST, plan, c)
    assert any("scope cap" in v for v in violations)


def test_ad_cap_rejected():
    c = ctx()
    plan = valid_plan(c)
    plan.allocations[0] = Allocation(ad_variant_id="ad_12", scope=ScopeRef(scope_id="scope_110"), allocation_usd=Decimal("56"))
    plan.unallocated_budget_usd = Decimal("14")
    violations = verify_plan(REQUEST, plan, c)
    assert any("ad cap" in v for v in violations)


def test_ineligible_scope_rejected():
    c = ctx()
    plan = valid_plan(c)
    plan.allocations = [Allocation(ad_variant_id="ad_13", scope=ScopeRef(scope_id="scope_99"), allocation_usd=Decimal("180"))]
    plan.unallocated_budget_usd = Decimal("0")
    plan.decision_metrics = []
    violations = verify_plan(REQUEST, plan, c)
    assert any("not eligible" in v for v in violations)


def test_secondary_fail_funding_rejected():
    c = ctx()
    plan = PlanProposal(
        allocations=[Allocation(ad_variant_id="ad_13", scope=ScopeRef(scope_id="scope_110"), allocation_usd=Decimal("70"))],
        unallocated_budget_usd=Decimal("110"),
        decision_metrics=[c.metrics[("ad_13", "scope_110")]],
        evidence_refs=[EvidenceRef(source_id="case_01", detail="x")],
        rationale="Video is cheaper per order.",
    )
    violations = verify_plan(REQUEST, plan, c)
    assert any("secondary gate" in v for v in violations)


def test_null_primary_funding_rejected():
    c = ctx()
    plan = PlanProposal(
        allocations=[Allocation(ad_variant_id="ad_14", scope=ScopeRef(scope_id="scope_29"), allocation_usd=Decimal("10"))],
        unallocated_budget_usd=Decimal("170"),
        decision_metrics=[c.metrics[("ad_14", "scope_29")]],
        evidence_refs=[EvidenceRef(source_id="case_01", detail="x")],
        rationale="Zero outcomes observed.",
    )
    violations = verify_plan(REQUEST, plan, c)
    assert any("null primary" in v for v in violations)


def test_unknown_evidence_rejected():
    c = ctx()
    plan = valid_plan(c)
    plan.evidence_refs = [EvidenceRef(source_id="outcome-report_9999", detail="fake")]
    violations = verify_plan(REQUEST, plan, c)
    assert any("does not exist" in v for v in violations)


def test_bad_timestamp_rejected():
    c = ctx()
    plan = valid_plan(c)
    plan.creative_recommendations[0].reference = "00:20–00:21"
    violations = verify_plan(REQUEST, plan, c)
    assert any("timestamp" in v.lower() or "segment" in v.lower() for v in violations)


def test_comparison_cost_fields_checked():
    c = ctx()
    plan = valid_plan(c)
    plan.comparisons = [Comparison(
        status="proposed", comparison_id=None, arms=["current opening", "order ahead shown first"],
        varied=["opening scene"], held_fixed=["Seattle audience", "copy"],
        decision_rule="Switch if cost per order falls and uninstalls stay <= 10%.",
        estimated_cost_usd=Decimal("40"), available_for_test_usd=Decimal("15"), fits_budget=True)]
    violations = verify_plan(REQUEST, plan, c)
    assert any("fits_budget" in v for v in violations)
