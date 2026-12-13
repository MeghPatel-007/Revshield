# revshield

> **Deterministic-verified campaign budget allocation agent**  
> *For marketing operators who must defend every dollar: a tool-calling agent proposes where to spend, and code proves the plan before it ships.*

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)
![Pydantic AI](https://img.shields.io/badge/Pydantic%20AI-v2-black.svg)

---

## 30-Second Elevator Pitch

A campaign has several ads, a fixed budget, one metric to optimize, and a second metric with a hard limit. Evidence arrives at different times: the cheapest ad by clicks may miss the limit, and the latest market's results may still be pending at decision time.

Free-form LLM plans fail exactly here: arithmetic slips, caps get exceeded, and results published after the cutoff get quoted as confirmed performance.

**revshield** is a Python CLI that, per marketing case, retrieves cutoff-safe evidence through read-only tools, lets a model propose a full allocation plan, and only ships plans a deterministic verifier accepts (budget reconciliation to the cent, scope/ad caps, eligibility, secondary-metric gate, evidence-ID citations). Accepted rows and traces checkpoint to JSONL; an independent evaluator then re-checks every case from evidence to decision.

---

## Key Features

1. **Cutoff-safe retrieval** — every tool applies the case `as_of` date internally; future reports surface only as pending metadata, never values.
2. **Deterministic money and metrics** — `Decimal` end to end; outcome counts take the latest settled snapshot per delivery; secondary rates pool numerator/denominator; a null cost-per-outcome is never treated as zero or ranked first.
3. **Verifier-gated plans** — `propose_plan` returns exact violations; the model repairs up to 3 attempts, then a valid all-unallocated fallback row is written. No unverified plan can ship.
4. **Media inspection** — ffmpeg extracts frames at exact video-segment timestamps, OpenCV picks the sharpest nearby frame, Pillow resizes to JPEG, and a vision model describes the frame. Results cache by content hash.
5. **Checkpointed batch runner** — concurrent workers, global rate limiter, single-writer JSONL append on case completion; reruns skip finished cases and can resume after interruption.
6. **Independent evaluator + usage report** — separate recomputation from raw evidence (not the verifier's code path) writes one verdict per case; token/cost totals come from per-call usage in traces.

---

## System Architecture

```mermaid
flowchart TD
    CLI["main.py CLI"] --> Runner["runner.py<br/>concurrency + limiter + checkpoint"]
    Runner --> Agent["agent.py<br/>Pydantic AI loop, fallback chain"]
    Agent --> Tools["tools.py<br/>brief / scopes / performance / AB / segments / peer"]
    Tools --> DB["db.py<br/>sqlite mode=ro, as_of enforced"]
    Tools --> Metrics["metrics.py<br/>Decimal metric computation"]
    Agent -->|propose_plan| Verifier["verifier.py<br/>budget, caps, gate, citations"]
    Verifier -->|reject: violations| Agent
    Verifier -->|accept| Row["OutputRow -> output.csv"]
    Tools --> Media["media.py<br/>ffmpeg + OpenCV + Pillow"]
    Media --> Vision["Vision model (Super-VL)"]
    Agent -.-> NIM["NVIDIA NIM<br/>OpenAI-compatible endpoint"]
    Vision -.-> NIM
    Row -.-> Eval["evaluator.py<br/>independent recomputation"]
    Checkpoint["JSONL checkpoint<br/>rows + traces"] -.-> Eval
    Checkpoint -.-> Usage["usage_report.py"]
```

- **CLI / runner** — parses args, loads `.env`, schedules cases, owns the checkpoint writer and the global rate limiter.
- **Agent loop** — Pydantic AI tool calling against an NVIDIA NIM OpenAI-compatible endpoint; fresh agent per case/model attempt; fallback chain steps down on 429/5xx/timeout/empty/malformed responses and logs the served model per attempt.
- **State model** — the JSONL checkpoint is the resume source of truth. A rerun skips completed `case_id`s and rebuilds `output.csv` from checkpointed rows; killing the process loses at most the in-flight cases.

---

## User Journey

```
1. Configure  ──▶  2. Run batch   ──▶  3. Inspect     ──▶  4. Evaluate
   (.env key)       (uv run main)     (CSV + traces)      (md verdicts)
```

1. **Configure** — put `NVIDIA_API_KEY` in `.env` (see `.env.example`); point `REVSHIELD_DATASET` at the dataset or run from a checkout that contains `dataset/`.
2. **Run** — `uv run python main.py --concurrency 4` executes cases; each finished case appends one checkpoint line immediately.
3. **Inspect** — `output.csv` holds one row per case; the checkpoint holds each row plus its full trace.
4. **Evaluate** — `uv run python -m revshield.evaluator --checkpoint <file> --md evaluation/evaluation.md` recomputes every metric independently and writes per-case verdicts.

---

## Allocation Rules

1. `cost_per_outcome = spend_usd / qualifying_outcomes` (confirmed outcomes only; zero outcomes → value `null`, count `0`).
2. `max_confirmed_outcomes = qualifying_outcomes` (confirmed count).
3. `net_value = qualifying_outcomes * unit_value - spend_usd`; unit value precedence: per-ad amount stated in the question text, then `outcome_value_usd`.
4. Secondary gate: a placement is fundable only with confirmed secondary evidence and `meets_limit = true` under the request operator (`<=`/`>=`, boundary inclusive). Pending/unavailable (`meets_limit: null`) is never funded.
5. Allocations + `unallocated_budget_usd` must equal `budget_usd` exactly; per-scope and per-ad caps are hard limits; only eligible scopes receive money.
6. Test proposals state both arms, what varies, what is held fixed, and a `decision_rule`; cost fields (`estimated_cost_usd`, `available_for_test_usd`, `fits_budget`) appear only when the request supplies prices.

---

## Quick Start (Local Setup)

### Prerequisites

- **Python:** 3.11+ (developed and tested on CPython 3.13)
- **uv:** current release, for environment and lockfile management
- **ffmpeg:** on `PATH`, or the bundled `imageio-ffmpeg` executable (used automatically)
- **NVIDIA NIM API key:** free-tier key works; set it as described below

### 1. Install and configure

```bash
uv sync
cp .env.example .env   # then set NVIDIA_API_KEY in .env (never commit it)
```

The dataset is not redistributed with this code. Run from a checkout containing `dataset/` (the runner resolves `../dataset` relative to `code/`), or set `REVSHIELD_DATASET=/path/to/dataset`. Expected inputs: the request CSVs, campaign briefs, eight SQLite databases, and `media/`.

### 2. Run one case, then a batch

```bash
# single tracer case (samples)
uv run python main.py --requests sample_marketing_requests.csv --cases case_02 \
  --output /tmp/one.csv --checkpoint /tmp/one.jsonl

# full scored batch with checkpointed resume
uv run python main.py --concurrency 4
```

Defaults: requests `marketing_requests.csv`, output `../output.csv` (repo root), checkpoint `runs/checkpoint-marketing_requests.jsonl`. `--stop-at 2026-12-13T11:30:00Z` stops starting new cases at a UTC deadline and fills never-started cases with deterministic all-unallocated rows.

This is a local CLI only. There is no hosted deployment, demo account, or live URL.

---

## Verification & Testing

```bash
uv run pytest -q
```

| Suite | Result |
| --- | --- |
| Full test suite (23 tests) | 23 passed (observed 2026-12-13) |

Suites cover: output-schema parsing against the 37 worked sample plans, golden recomputation of all 270 sample decision-metric entries, constructed verifier cases (caps, eligibility, secondary gate, null-primary, citations, timestamps, test-cost consistency), hypothesis properties for budget reconciliation, tool-layer behavior, CSV money emission, media frame extraction, and evaluator pass/fail behavior. No test calls a model API.

---

## Technology Stack

| Layer | Technologies |
| ----- | ------------ |
| **Language** | Python 3.11+ (tested on 3.13) |
| **Agent framework** | Pydantic AI v2 (`OpenAIChatModel` + `OpenAIProvider`) |
| **Model provider** | NVIDIA NIM, OpenAI-compatible endpoint |
| **Validation** | Pydantic v2 (`Decimal` money fields) |
| **Data** | stdlib `sqlite3` read-only URIs + CSV, `python-dotenv` |
| **Media** | Pillow, OpenCV headless, imageio-ffmpeg |
| **Rate control** | aiolimiter (global pacing) + in-loop backoff/step-down |
| **Testing** | pytest, hypothesis |

Model routing (current default chain in `config.py`): agent primary `nvidia/nemotron-3.5-lightning-30b-a3b`, then `nvidia/nemotron-3-ultra-550b-a55b`, `z-ai/glm-5.3-flash`, `moonshotai/kimi-k3.1-pro`; vision primary `nvidia/nemotron-3.5-super-vl-120b-a12b`. Minimax/Mistral deployments reported DEGRADED by NIM during development and are filtered out of the active chain.

---

## Repository Structure

```text
code/
├── main.py                 # CLI entry point
├── pyproject.toml          # dependencies (uv)
├── uv.lock
├── README.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── LICENSE
├── .env.example
├── src/revshield/
│   ├── config.py           # dataset path + model chain config
│   ├── schemas.py          # Pydantic output/plan schemas
│   ├── db.py               # read-only sqlite, as_of enforcement
│   ├── metrics.py          # funnel/primary/secondary computation
│   ├── tools.py            # agent-facing read-only tools
│   ├── media.py            # ffmpeg frames, vision inspection cache
│   ├── verifier.py         # deterministic plan checks
│   ├── agent.py            # model loop, step-down, fallback
│   ├── runner.py           # batch run, limiter, checkpoint, CSV writer
│   ├── evaluator.py        # independent per-case verdicts
│   └── usage_report.py     # token/cost report from traces
├── tests/                  # schema, golden, verifier, property, media, evaluator tests
└── evaluation/             # evaluation.md + usage_report.md (generated)
```

---

## Documentation Index

- :wrench: [**Contributing**](CONTRIBUTING.md) — workflow, commits, scope boundaries.
- :lock: [**Security policy**](SECURITY.md) — reporting and secrets handling.
- :handshake: [**Code of conduct**](CODE_OF_CONDUCT.md) — project behavior rules.
- :scroll: [**License**](LICENSE) — MIT terms.

---

## Local CLI Only

There is no hosted deployment. Runs execute locally against a dataset directory and an external model API. State that matters (`runs/` checkpoints and media cache) is instance-local files; deleting `runs/` loses resume progress but never corrupts a finished CSV already written.

---

## Security & Disclosure

- **Credential safety:** `NVIDIA_API_KEY` is the only secret. It stays in environment variables or a local `.env` (gitignored). `.env.example` holds dummies only. Never commit `.env`, checkpoints containing secrets, or archives built from a dirty tree.
- **Vulnerability reporting:** see [SECURITY.md](SECURITY.md).
- **Accepted limits:** free-tier provider degradation (HTTP 429/5xx, degraded functions) is handled by step-down and checkpointing, not treated as a security boundary.

---

## Assumptions and Limits

- The dataset, briefs, databases, and media are challenge inputs (synthetic figures). They are **not** included in this repository and must be supplied locally.
- A run requires network access to the NIM endpoint and a valid API key; free-tier rate limits and credit behavior are provider-controlled and were observed to degrade mid-run.
- Model output is nondeterministic even at temperature 0 (provider variance). Reproduce runs by checkpoint identity, not by expecting byte-identical proposals.
- The verifier guarantees hard constraints (budget, caps, eligibility, secondary gate, cutoff, citations). It does not guarantee allocation optimality; the independent evaluator reports reasoning quality per case.
- Super-VL is used for vision inspection; as an agent model it malformed tool arguments repeatedly in testing and is therefore last in the agent fallback chain.
- Generated artifacts (`output.csv`, checkpoints, evaluation reports) are outputs of a run, not source. The submitted `output.csv` must come from the runner, never hand-edited.

---

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before opening a pull request.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Acknowledgements

- **NVIDIA NIM** for the OpenAI-compatible inference endpoint.
- **Pydantic AI** for the typed agent/tool framework.
- The synthetic campaign dataset authors, whose worked sample plans serve as this project's golden tests.
