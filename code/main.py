"""Entry point: python main.py [--requests CSV] [--cases id1,id2] [--output PATH] [--checkpoint PATH]"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
load_dotenv(Path(__file__).resolve().parent / ".env", override=True)

from revshield.config import ModelConfig, resolve_dataset_dir
from revshield.db import Repository
from revshield.runner import run_cases


def main() -> int:
    parser = argparse.ArgumentParser(description="revshield campaign allocation runner")
    parser.add_argument("--requests", default="marketing_requests.csv", help="requests CSV inside dataset dir")
    parser.add_argument("--cases", default="", help="comma-separated case_ids (default: all rows)")
    parser.add_argument("--dataset", default="", help="dataset dir override")
    parser.add_argument("--output", default="", help="output CSV path (default: repo root output.csv)")
    parser.add_argument("--checkpoint", default="", help="checkpoint JSONL path")
    parser.add_argument("--concurrency", type=int, default=1, help="parallel cases (default 1)")
    parser.add_argument("--stop-at", default="", help="ISO UTC hard stop for new case starts, e.g. 2026-12-13T11:30:00Z")
    args = parser.parse_args()

    dataset_dir = Path(args.dataset) if args.dataset else resolve_dataset_dir()
    repo_root = Path(__file__).resolve().parent.parent
    output_csv = Path(args.output) if args.output else repo_root / "output.csv"
    checkpoint = Path(args.checkpoint) if args.checkpoint else Path(__file__).resolve().parent / "runs" / f"checkpoint-{Path(args.requests).stem}.jsonl"

    repo = Repository(dataset_dir, requests_csv=args.requests)
    all_requests = repo.requests()
    if args.cases:
        wanted = [c.strip() for c in args.cases.split(",") if c.strip()]
        requests = [all_requests[c] for c in wanted]
    else:
        requests = list(all_requests.values())

    model_config = ModelConfig.from_env()
    if not model_config.api_key:
        print("NVIDIA_API_KEY is not set", file=sys.stderr)
        return 2
    print(f"dataset={dataset_dir} requests={args.requests} cases={len(requests)} model={model_config.agent_model} concurrency={args.concurrency}", flush=True)
    if args.concurrency > 1:
        import asyncio
        from datetime import datetime, timezone

        from revshield.runner import run_cases_async

        stop_at = None
        if args.stop_at:
            stop_at = datetime.fromisoformat(args.stop_at.replace("Z", "+00:00"))
            if stop_at.tzinfo is None:
                stop_at = stop_at.replace(tzinfo=timezone.utc)
        asyncio.run(run_cases_async(repo, requests, model_config, output_csv, checkpoint, concurrency=args.concurrency, stop_at=stop_at))
    else:
        run_cases(repo, requests, model_config, output_csv, checkpoint)
    print(f"wrote {output_csv} checkpoint={checkpoint}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
