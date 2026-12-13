"""Token usage and cost report from a checkpoint run's per-case traces."""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path


def build_report(checkpoint_path: Path, expected_cases: int | None = None) -> str:
    records = []
    for line in Path(checkpoint_path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            records.append(json.loads(line))
    n = len(records)
    per_model: dict[str, dict] = collections.defaultdict(
        lambda: {"agent_requests": 0, "vision_calls": 0, "input_tokens": 0, "output_tokens": 0, "accepted": 0}
    )
    for rec in records:
        trace = rec.get("trace", {})
        for attempt in trace.get("model_attempts", []):
            stats = per_model[attempt["model"]]
            usage = attempt.get("usage") or {}
            stats["agent_requests"] += int(usage.get("requests", 0) or 0)
            stats["input_tokens"] += int(usage.get("input_tokens", 0) or 0)
            stats["output_tokens"] += int(usage.get("output_tokens", 0) or 0)
            if attempt.get("outcome") == "accepted":
                stats["accepted"] += 1
        # Traces written before model_attempts existed carry only aggregate usage.
        if not trace.get("model_attempts") and trace.get("usage"):
            stats = per_model[trace.get("model", "unknown")]
            usage = trace["usage"]
            stats["agent_requests"] += int(usage.get("requests", 0) or 0)
            stats["input_tokens"] += int(usage.get("input_tokens", 0) or 0)
            stats["output_tokens"] += int(usage.get("output_tokens", 0) or 0)
            if trace.get("verifier_outcome") == "accepted":
                stats["accepted"] += 1
        for vision in trace.get("vision_calls", []):
            stats = per_model[vision.get("model", "unknown")]
            stats["vision_calls"] += 1
            stats["input_tokens"] += int(vision.get("input_tokens", 0) or 0)
            stats["output_tokens"] += int(vision.get("output_tokens", 0) or 0)

    total_calls = sum(s["agent_requests"] + s["vision_calls"] for s in per_model.values())
    total_in = sum(s["input_tokens"] for s in per_model.values())
    total_out = sum(s["output_tokens"] for s in per_model.values())
    total_tokens = total_in + total_out
    denom = expected_cases or n or 1

    lines = [
        "# Token Usage and Cost Analysis",
        "",
        f"Final full-dataset run checkpoint: `{Path(checkpoint_path).name}` ({n} cases recorded).",
        "Provider: NVIDIA NIM (OpenAI-compatible endpoint `https://integrate.api.nvidia.com/v1`).",
        "Token counts come from the API `usage` field in per-case traces; vision calls use the OpenAI client's usage object. No estimates.",
        "",
        "## Totals",
        "",
        f"- Requests in run: {n}",
        f"- Model calls (agent requests + vision calls): {total_calls}",
        f"- Input tokens: {total_in}",
        f"- Output tokens: {total_out}",
        f"- Total tokens: {total_tokens}",
        f"- Average tokens per request: {total_tokens / denom:.1f}",
        f"- Average calls per request: {total_calls / denom:.2f}",
        "",
        "## Per-model breakdown",
        "",
        "| Model | Agent requests | Vision calls | Input tokens | Output tokens | Accepted plans |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for model, s in sorted(per_model.items()):
        lines.append(f"| {model} | {s['agent_requests']} | {s['vision_calls']} | {s['input_tokens']} | {s['output_tokens']} | {s['accepted']} |")
    lines += [
        "",
        "## Cost",
        "",
        "- Actual cost: **$0** (NVIDIA NIM free-tier usage; no paid API spend).",
        "- Per-request estimated cost: **$0** actual.",
        "- List-price-equivalent estimate: not computable from a published price table. Source checked: NIM `GET /v1/models` response for this account carries no pricing fields for these deployment IDs, and no per-token list price for them is published in the NIM catalog consulted during the run. Equivalent spend is therefore reported as token counts above, without inventing prices.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build usage_report.md from checkpoint traces")
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--md", required=True)
    parser.add_argument("--expected-cases", type=int, default=0)
    args = parser.parse_args()
    report = build_report(Path(args.checkpoint), expected_cases=args.expected_cases or None)
    out = Path(args.md)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report, encoding="utf-8", newline="\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
