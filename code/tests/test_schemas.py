"""All 37 sample outputs parse into schemas and reconcile to request budgets."""
import json
from decimal import Decimal

from revshield.schemas import (
    Allocation,
    Comparison,
    CreativeRecommendation,
    DecisionMetric,
    EvidenceRef,
    OutputRow,
    ScopeRef,
)


def _row(case_id, raw):
    return OutputRow(
        case_id=case_id,
        allocations=[Allocation.model_validate(a) for a in json.loads(raw["allocations_json"])],
        unallocated_budget_usd=Decimal(raw["unallocated_budget_usd"]),
        decision_metrics=[DecisionMetric.model_validate(d) for d in json.loads(raw["decision_metrics_json"])],
        creative_recommendations=[CreativeRecommendation.model_validate(c) for c in json.loads(raw["creative_recommendations_json"])],
        comparisons=[Comparison.model_validate(c) for c in json.loads(raw["comparisons_json"])],
        evidence_refs=[EvidenceRef.model_validate(e) for e in json.loads(raw["evidence_refs_json"])],
        rationale=raw["rationale"],
    )


def test_all_37_samples_parse(sample_requests, sample_outputs):
    assert len(sample_outputs) == 37
    for case_id, raw in sample_outputs.items():
        row = _row(case_id, raw)
        assert row.case_id in sample_requests


def test_sample_budgets_reconcile(sample_requests, sample_outputs):
    for case_id, raw in sample_outputs.items():
        row = _row(case_id, raw)
        total = sum((a.allocation_usd for a in row.allocations), Decimal("0"))
        budget = Decimal(sample_requests[case_id]["budget_usd"])
        assert total + row.unallocated_budget_usd == budget, case_id


def test_json_cells_are_arrays(sample_outputs):
    for raw in sample_outputs.values():
        for col in ("allocations_json", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "evidence_refs_json"):
            parsed = json.loads(raw[col])
            assert isinstance(parsed, list), col
            assert all(isinstance(x, dict) for x in parsed), col
