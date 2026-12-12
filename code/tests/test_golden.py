"""Recompute decision metrics for all 37 samples and compare to worked plans.

Verifies locked rules: latest settled outcome snapshot wins, pooled secondary,
per-objective primary formulas, statuses, meets_limit (incl. >= cases).
"""
import json
from decimal import Decimal

import pytest

from revshield.db import Repository
from revshield.metrics import compute_metrics

TOL = Decimal("0.011")


@pytest.fixture(scope="module")
def repo(dataset_dir):
    repository = Repository(dataset_dir, requests_csv="sample_marketing_requests.csv")
    yield repository
    repository.close()


def _close(sample_value, recomputed) -> bool:
    if sample_value is None or recomputed is None:
        return sample_value is None and recomputed is None
    return abs(Decimal(str(sample_value)) - recomputed) <= TOL


def test_golden_decision_metrics(repo, sample_requests, sample_outputs):
    mismatches: list[str] = []
    for case_id, raw in sorted(sample_outputs.items()):
        request = sample_requests[case_id]
        ev = repo.gather_case(request)
        recomputed = {(m.ad_variant_id, m.scope.scope_id): m for m in compute_metrics(request, ev)}
        for sample_dm in json.loads(raw["decision_metrics_json"]):
            key = (sample_dm["ad_variant_id"], sample_dm["scope"]["scope_id"])
            entry = recomputed.get(key)
            if entry is None:
                mismatches.append(f"{case_id} {key}: no recomputed entry")
                continue
            if sample_dm.get("spend_usd") is not None and not _close(sample_dm["spend_usd"], entry.spend_usd):
                mismatches.append(f"{case_id} {key}: spend {sample_dm.get('spend_usd')} != {entry.spend_usd}")
            if sample_dm.get("qualifying_outcomes") is not None and sample_dm["qualifying_outcomes"] != entry.qualifying_outcomes:
                mismatches.append(f"{case_id} {key}: outcomes {sample_dm['qualifying_outcomes']} != {entry.qualifying_outcomes}")
            if not _close(sample_dm["primary"].get("value"), entry.primary.value):
                mismatches.append(f"{case_id} {key}: primary {sample_dm['primary'].get('value')} != {entry.primary.value}")
            if sample_dm["primary"].get("status") != entry.primary.status:
                mismatches.append(f"{case_id} {key}: primary status {sample_dm['primary'].get('status')} != {entry.primary.status}")
            if not _close(sample_dm["secondary"].get("value"), entry.secondary.value):
                mismatches.append(f"{case_id} {key}: secondary {sample_dm['secondary'].get('value')} != {entry.secondary.value}")
            if sample_dm["secondary"].get("status") != entry.secondary.status:
                mismatches.append(f"{case_id} {key}: secondary status {sample_dm['secondary'].get('status')} != {entry.secondary.status}")
            if sample_dm["secondary"].get("meets_limit") != entry.secondary.meets_limit:
                mismatches.append(f"{case_id} {key}: meets {sample_dm['secondary'].get('meets_limit')} != {entry.secondary.meets_limit}")
    assert not mismatches, "\n".join(mismatches[:40])
