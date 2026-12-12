"""CSV writer: money emits as JSON numbers, cells are single-line JSON arrays."""
import json
from decimal import Decimal

from revshield.runner import row_to_csv_dict
from revshield.schemas import (
    Allocation,
    DecisionMetric,
    EvidenceRef,
    OutputRow,
    PrimaryMetric,
    ScopeRef,
    SecondaryMetric,
)


def _row() -> OutputRow:
    return OutputRow(
        case_id="case_x",
        allocations=[Allocation(ad_variant_id="ad_1", scope=ScopeRef(scope_id="scope_1"), allocation_usd=Decimal("55"))],
        unallocated_budget_usd=Decimal("17.50"),
        decision_metrics=[DecisionMetric(
            ad_variant_id="ad_1", scope=ScopeRef(scope_id="scope_1"),
            spend_usd=Decimal("72"), qualifying_outcomes=12,
            primary=PrimaryMetric(name="cost_per_outcome", value=Decimal("6"), unit="USD", status="confirmed"),
            secondary=SecondaryMetric(name="m", value=Decimal("4.25"), unit="percent", status="confirmed", operator="<=", limit=Decimal("10"), meets_limit=True),
        )],
        evidence_refs=[EvidenceRef(source_id="case_x", detail="budget")],
        rationale="test row",
    )


def test_writer_emits_numbers_not_strings():
    csv_row = row_to_csv_dict(_row())
    allocs = json.loads(csv_row["allocations_json"])
    assert allocs[0]["allocation_usd"] == 55
    assert isinstance(allocs[0]["allocation_usd"], int)
    dm = json.loads(csv_row["decision_metrics_json"])
    assert dm[0]["primary"]["value"] == 6
    assert dm[0]["secondary"]["value"] == 4.25
    assert csv_row["unallocated_budget_usd"] == "17.5"
    for col in ("allocations_json", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "evidence_refs_json"):
        assert "\n" not in csv_row[col]
