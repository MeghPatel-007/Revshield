"""Hypothesis invariants: budget reconciliation and cap respect are never bypassed."""
from decimal import Decimal

from hypothesis import given, settings
from hypothesis import strategies as st

from revshield.schemas import (
    Allocation,
    DecisionMetric,
    EvidenceRef,
    PlanProposal,
    PrimaryMetric,
    ScopeRef,
    SecondaryMetric,
)
from revshield.verifier import VerifyContext, verify_plan

REQUEST = {"case_id": "case_x", "budget_usd": "0", "as_of": "2026-01-01"}


def _entry() -> DecisionMetric:
    return DecisionMetric(
        ad_variant_id="ad_1", scope=ScopeRef(scope_id="scope_1"),
        spend_usd=Decimal("10"), qualifying_outcomes=2,
        primary=PrimaryMetric(name="cost_per_outcome", value=Decimal("5"), unit="USD", status="confirmed"),
        secondary=SecondaryMetric(name="m", value=Decimal("1"), unit="percent", status="confirmed", operator="<=", limit=Decimal("10"), meets_limit=True),
    )


def _ctx(budget: Decimal) -> VerifyContext:
    return VerifyContext(
        budget_usd=budget,
        scopes={"scope_1": {"scope_id": "scope_1", "eligible": 1, "max_spend_usd": None}},
        ad_caps={},
        metrics={("ad_1", "scope_1"): _entry()},
        evidence_ids={"case_x"},
        segments_by_ad={},
    )


@settings(max_examples=60)
@given(
    budget=st.integers(min_value=0, max_value=1000),
    amount=st.integers(min_value=0, max_value=1200),
)
def test_reconciliation_invariant(budget, amount):
    ctx = _ctx(Decimal(budget))
    plan = PlanProposal(
        allocations=[Allocation(ad_variant_id="ad_1", scope=ScopeRef(scope_id="scope_1"), allocation_usd=Decimal(amount if amount > 0 else 1))],
        unallocated_budget_usd=Decimal(budget) - Decimal(amount if amount > 0 else 1),
        decision_metrics=[_entry()],
        evidence_refs=[EvidenceRef(source_id="case_x", detail="budget")],
        rationale="property test",
    )
    violations = verify_plan(REQUEST, plan, ctx)
    effective = amount if amount > 0 else 1
    if effective <= budget:
        assert violations == []
    else:
        assert violations != []
