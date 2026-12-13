"""Batch runner: checkpoint JSONL (single-writer append on completion), CSV writer."""
from __future__ import annotations

import csv
import json
import threading
from decimal import Decimal
from pathlib import Path

from .agent import run_case
from .config import ModelConfig
from .db import Repository
from .schemas import OutputRow

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]


def _jsonable(value):
    if isinstance(value, Decimal):
        return int(value) if value == value.to_integral_value() else float(value)
    if isinstance(value, dict):
        return {k: _jsonable(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_jsonable(v) for v in value]
    return value


def row_to_csv_dict(row: OutputRow) -> dict:
    def dump(items) -> str:
        return json.dumps(_jsonable(items), ensure_ascii=False, separators=(",", ":"))

    data = row.model_dump(mode="python")
    return {
        "case_id": row.case_id,
        "allocations_json": dump(data["allocations"]),
        "unallocated_budget_usd": str(_jsonable(row.unallocated_budget_usd)),
        "decision_metrics_json": dump(data["decision_metrics"]),
        "creative_recommendations_json": dump(data["creative_recommendations"]),
        "comparisons_json": dump(data["comparisons"]),
        "evidence_refs_json": dump(data["evidence_refs"]),
        "rationale": row.rationale,
    }


class Checkpointer:
    """One writer appends each finished case as a single line; workers never write directly."""

    def __init__(self, path: Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self.completed: dict[str, dict] = {}
        if self.path.exists():
            for line in self.path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(record.get("case_id"), str):
                    self.completed[record["case_id"]] = record

    def append(self, case_id: str, row: OutputRow, trace: dict) -> None:
        record = {"case_id": case_id, "row": row.model_dump(mode="json"), "trace": trace}
        line = json.dumps(record, ensure_ascii=False, default=str)
        with self._lock:
            with open(self.path, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
                fh.flush()
        self.completed[case_id] = record


async def run_cases_async(
    repo: Repository,
    requests: list[dict],
    model_config: ModelConfig,
    output_csv: Path,
    checkpoint_path: Path,
    agent=None,
    concurrency: int = 3,
) -> list[OutputRow]:
    import asyncio

    from .agent import build_agent

    if agent is None:
        agent = build_agent(model_config)
    checkpointer = Checkpointer(checkpoint_path)
    semaphore = asyncio.Semaphore(concurrency)
    try:
        from aiolimiter import AsyncLimiter

        limiter = AsyncLimiter(30, 60)  # global case-start pacing: 30/min
    except Exception:
        limiter = None
    results: dict[str, OutputRow] = {}

    async def worker(request: dict) -> None:
        case_id = request["case_id"]
        done = checkpointer.completed.get(case_id)
        if done is not None:
            results[case_id] = OutputRow.model_validate(done["row"])
            print(f"[skip-done] {case_id}", flush=True)
            return
        if limiter is not None:
            await limiter.acquire()
        async with semaphore:
            row, trace = await asyncio.to_thread(run_case, repo, request, model_config, agent)
        checkpointer.append(case_id, row, trace)
        results[case_id] = row
        print(f"[done:{trace['verifier_outcome']}] {case_id} attempts={trace['attempts']} "
              f"calls={len(trace['tool_calls'])} usage={trace.get('usage')}", flush=True)

    await asyncio.gather(*(worker(r) for r in requests))
    rows = [results[r["case_id"]] for r in requests]
    output_csv = Path(output_csv)
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(output_csv, "w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(row_to_csv_dict(row))
    return rows


def run_cases(
    repo: Repository,
    requests: list[dict],
    model_config: ModelConfig,
    output_csv: Path,
    checkpoint_path: Path,
    agent=None,
) -> list[OutputRow]:
    from .agent import build_agent

    if agent is None:
        agent = build_agent(model_config)
    checkpointer = Checkpointer(checkpoint_path)
    rows: list[OutputRow] = []
    for request in requests:
        case_id = request["case_id"]
        done = checkpointer.completed.get(case_id)
        if done is not None:
            row = OutputRow.model_validate(done["row"])
            rows.append(row)
            print(f"[skip-done] {case_id}", flush=True)
            continue
        row, trace = run_case(repo, request, model_config, agent=agent)
        checkpointer.append(case_id, row, trace)
        import time

        time.sleep(5)
        rows.append(row)
        print(f"[done:{trace['verifier_outcome']}] {case_id} attempts={trace['attempts']} "
              f"calls={len(trace['tool_calls'])} usage={trace.get('usage')}", flush=True)

    output_csv = Path(output_csv)
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(output_csv, "w", encoding="utf-8", newline="\n") as fh:
        writer = csv.DictWriter(fh, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(row_to_csv_dict(row))
    return rows
