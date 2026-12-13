"""Evaluator verdicts on fabricated valid/tampered rows (Phase 3)."""
from decimal import Decimal

from revshield.db import Repository
from revshield.evaluator import evaluate_case
from revshield.metrics import compute_metrics, rank_fundable
from revshield.schemas import Allocation, OutputRow


def _valid_row(repo, request):
    ev = repo.gather_case(request)
    metrics = compute_metrics(request, ev)
    eligible_scopes = {s["scope_id"] for s in ev.scopes if s["eligible"] == 1}
    ranked = [m for m in rank_fundable(metrics, request["objective"]) if m.scope.scope_id in eligible_scopes]
    budget = Decimal(request["budget_usd"])
    allocations = []
    spent = Decimal("0")
    per_scope: dict[str, Decimal] = {}
    scope_caps = {s["scope_id"]: (Decimal(str(s["max_spend_usd"])) if s["max_spend_usd"] is not None else None) for s in ev.scopes}
    for m in ranked:
        remaining = budget - spent
        if remaining <= 0:
            break
        scope_cap = scope_caps[m.scope.scope_id]
        scope_left = remaining if scope_cap is None else max(Decimal("0"), scope_cap - per_scope.get(m.scope.scope_id, Decimal("0")))
        ad_cap = ev.ad_caps.get((m.scope.scope_id, m.ad_variant_id), remaining)
        amount = min(remaining, scope_left, ad_cap)
        if amount <= 0:
            continue
        allocations.append(Allocation(ad_variant_id=m.ad_variant_id, scope=m.scope, allocation_usd=amount))
        spent += amount
        per_scope[m.scope.scope_id] = per_scope.get(m.scope.scope_id, Decimal("0")) + amount
    return OutputRow(
        case_id=request["case_id"], allocations=allocations,
        unallocated_budget_usd=budget - spent, decision_metrics=metrics,
        evidence_refs=[], rationale="fabricated valid row",
    )


def test_evaluator_passes_valid_row(dataset_dir, sample_requests):
    repo = Repository(dataset_dir, requests_csv="sample_marketing_requests.csv")
    request = sample_requests["case_02"]
    row = _valid_row(repo, request)
    trace = {"as_of": request["as_of"], "tool_calls": [{"tool": t} for t in ("get_brief", "get_scopes_and_limits", "get_performance")], "verifier_outcome": "accepted"}
    verdict = evaluate_case(request, row, trace, repo)
    assert verdict["verdict"] == "pass", verdict
    repo.close()


def test_evaluator_fails_tampered_budget(dataset_dir, sample_requests):
    repo = Repository(dataset_dir, requests_csv="sample_marketing_requests.csv")
    request = sample_requests["case_02"]
    row = _valid_row(repo, request)
    row.unallocated_budget_usd += Decimal("1")
    trace = {"as_of": request["as_of"], "tool_calls": [{"tool": t} for t in ("get_brief", "get_scopes_and_limits", "get_performance")], "verifier_outcome": "accepted"}
    verdict = evaluate_case(request, row, trace, repo)
    assert verdict["verdict"] == "fail"
    assert any(c["check"] == "budget_reconciles" and c["status"] == "fail" for c in verdict["checks"])
    repo.close()
