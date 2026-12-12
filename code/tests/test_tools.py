"""Tool-layer checks without model calls (Phase 2)."""
import pytest

from revshield.db import Repository
from revshield.tools import CaseTools


@pytest.fixture(scope="module")
def tools(dataset_dir, sample_requests):
    repo = Repository(dataset_dir, requests_csv="sample_marketing_requests.csv")
    yield CaseTools(repo, sample_requests["case_02"])
    repo.close()


def test_brief_and_scopes(tools):
    brief = tools.get_brief()
    assert brief["case_id"] == "case_02"
    assert brief["budget_usd"] == 171 or brief["budget_usd"] == 171.0
    scoped = tools.get_scopes_and_limits()
    assert scoped["scopes"]
    assert all("eligible" in s for s in scoped["scopes"])


def test_performance_entries_have_evidence(tools):
    perf = tools.get_performance()
    assert perf["decision_metrics"]
    for entry in perf["decision_metrics"]:
        assert entry["evidence_ids"], entry
        assert entry["secondary"]["operator"] in ("<=", ">=")
    fundable = {(r["ad_variant_id"], r["scope_id"]) for r in perf["fundable_ranked"]}
    by_key = {(e["ad_variant_id"], e["scope_id"]): e for e in perf["decision_metrics"]}
    for key in fundable:
        assert by_key[key]["fundable"] is True


def test_peer_comparability_campaign_ad(tools):
    perf = tools.get_performance()
    ad_id = perf["decision_metrics"][0]["ad_variant_id"]
    result = tools.get_peer_comparability(ad_id)
    assert result["comparable"] is True
    assert result["ad_source"] == "campaign"
