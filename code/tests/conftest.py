import csv
from decimal import Decimal
from pathlib import Path

import pytest

DATASET = Path(__file__).resolve().parents[2] / "dataset"


@pytest.fixture(scope="session")
def dataset_dir() -> Path:
    return DATASET


@pytest.fixture(scope="session")
def sample_requests() -> dict[str, dict]:
    with open(DATASET / "sample_marketing_requests.csv", encoding="utf-8", newline="") as fh:
        return {row["case_id"]: row for row in csv.DictReader(fh)}


@pytest.fixture(scope="session")
def sample_outputs() -> dict[str, dict]:
    with open(DATASET / "sample_output.csv", encoding="utf-8", newline="") as fh:
        return {row["case_id"]: row for row in csv.DictReader(fh)}


def dec(value) -> Decimal:
    return Decimal(str(value))
