# PRD: `revshield` — Campaign Budget Allocation Agent & Evaluator

**Challenge:** HackerRank Orchestrate, December 2026 — "Are the Campaigns Working?"\
**Version:** 1.0 (final stack locked) · **Date:** 2026-12-12\
**Status:** Ready to build, gated by the smoke test in §9

---

## 1. Summary

Build a Python agent that, for each of 500 marketing requests, recommends which ads to fund, where to run them, and how to split the client's budget. The agent may also recommend a creative edit or an A/B test. It must leave unsupported spend unallocated and explain what would change the plan. Alongside it, build an evaluator that checks the whole pipeline, from evidence retrieval to the final decision, and a token and cost report.

**Design stance:** the model drives a real tool-calling loop and makes the decisions. Code computes every number, enforces every limit, and rejects any plan that breaks one. The model never writes SQL, never does arithmetic, and can never ship a plan the verifier has not accepted.

## 2. Goals and non-goals

### Goals

1. A valid `output.csv` with one row for every `case_id` in `marketing_requests.csv` (500 rows), all `*_json` cells valid arrays of objects.
2. Plans that respect the client's objective, `budget_usd`, scope and ad caps, and secondary-metric limit, using only evidence available by `as_of`.
3. Grounded creative and test recommendations that cite exact IDs, timestamps, image details or copy lines.
4. `evaluation/evaluation.md` with one verdict per scored `case_id`, and `evaluation/usage_report.md` from the final full run.
5. A clean `code.zip` and a design the author can defend in the AI interview.

### Non-goals

- No branch logic keyed to individual `case_id` values.
- No writes to the provided datasets or `media/`.
- No multi-agent roleplay or graph state machines.
- No LLM-written SQL.

## 3. Inputs

| Input | Use |
| --- | --- |
| `marketing_requests.csv` (500) / `sample_marketing_requests.csv` (37) | Requests to plan. Use `case_id` for case scopes, `scope_id` for deliveries, `campaign_id` for the shared brief. |
| `sample_output.csv`, `output.csv` header, JSON field guide | Output contract and worked examples. |
| Campaign briefs | Goal, audience, qualifying outcome, budget, deadline. |
| `case_scopes.sqlite` | Client and peer markets, audiences, placements. Client scopes carry eligibility and spend limits. |
| `ad_limits.sqlite` | Ad-specific spend or fulfillment limits. |
| `ads.sqlite`, `media/` | Client and competitor creatives, ad IDs, media paths. |
| `delivery_report.sqlite` | Impressions, engagement, spend by delivery segment. |
| `outcome_reports.sqlite` | Funnel and outcome snapshots, publication dates, measurement definitions. |
| `secondary_reports.sqlite` | Secondary metrics with counts and review windows. |
| `ab_tests.sqlite` | Completed comparison designs and arm assignments. |
| `video_segment_metrics.sqlite` | Timestamp ranges and engagement for selected videos. |

Exact column names and enum values are **unknown until the Phase 0 schema audit** (§10). Nothing below assumes them.

## 4. Required outputs

### `output.csv`

Columns: `case_id`, `allocations_json`, `unallocated_budget_usd`, `decision_metrics_json`, `creative_recommendations_json`, `comparisons_json`, `evidence_refs_json`, `rationale`. Every `*_json` cell is an array of objects, or `[]`. Extra fields (forecasts, uncertainty bounds, test feasibility) are added when the request calls for them.

### Deliverables in `code.zip`

- Source, `README.md`, `pyproject.toml`, lockfile.
- `evaluation/evaluation.md` (one verdict per scored `case_id`).
- `evaluation/usage_report.md` (single report from the final full-dataset run).
- No `.env`, keys, `.venv/`, datasets, or `media/`.

## 5. Domain rules (the verifier enforces these)

1. **Cutoff.** Only evidence published on or before `as_of` counts as confirmed. Later or missing data is **pending**: reported as pending, never used as confirmed performance, and the plan states what would change when it lands.
2. **Objective.** Optimize the campaign's primary metric in the right direction (maximize value or minimize cost per confirmed outcome), measured as the funnel runs from first interaction to the client's qualifying outcome.
3. **Secondary limit.** Every funded placement must satisfy the client's secondary metric limit (operator and threshold respected exactly, including boundary values).
4. **Caps.** Total allocation never exceeds `budget_usd`; no scope or ad exceeds its cap in `case_scopes.sqlite` or `ad_limits.sqlite`; only eligible scopes receive money.
5. **Unallocated.** Budget without supporting evidence stays unallocated. `unallocated_budget_usd` is computed from rollout allocations alone, never from test costs.
6. **Delivery vs creative.** Delivery dimensions (country, region, language, age band, platform, placement, date, device) decide *where* to invest. Creative tags decide *what to keep or test*.
7. **A/B credit.** A creative element gets credit only if the comparison holds audience, placement and offer fixed. Otherwise the claim is about the whole ad. Language comparisons check both the ad-copy language and the audience language setting.
8. **Peer benchmarks** are used only when goal, audience and measurement window are comparable, via a coded check that returns comparable/not and the reason.
9. **Test proposals** state what is compared, what is held fixed, and which primary/secondary result would change the plan. If test prices are given, cost includes both arms and any one-time fees, compared with budget remaining after rollout. If a result-by-date is given, the timeline includes delivery and reporting time.
10. **Citations.** Cited video timestamps are measured from the start of the linked original video and must fall in real segment ranges. If which portion played matters, include the window bounds.
11. **Money** is handled as integer cents or `Decimal`, never floats.

## 6. Architecture

### 6.1 Final stack

| Layer | Choice | Notes |
| --- | --- | --- |
| Runtime | Python 3.11+, `uv`, WSL | Repo and venv on the Linux filesystem, not `/mnt/c`. |
| Provider | **NVIDIA NIM** via OpenAI-compatible endpoint | One key for text and vision. |
| Orchestration | **Pydantic AI** with `OpenAIProvider(base_url=...)` | Pinned version. Fallback: plain `openai` SDK loop. |
| Validation | Pydantic v2 | Schemas for all eight output columns and all tool I/O. |
| Data access | stdlib `sqlite3`, `file:<path>?mode=ro`, `uri=True` | `immutable=1` only if WAL files block opening. |
| Media | Pillow + `imageio-ffmpeg` + `opencv-python-headless` | ffmpeg for exact-timestamp frames; Pillow to resize/JPEG; OpenCV for frame selection (sharpest or most distinct frame near a timestamp). |
| Rate control | `aiolimiter` + `tenacity` | Global limiter, backoff with jitter on 429/5xx. |
| Testing | `pytest` + `hypothesis` | Deterministic checks plus golden checks on the 37 samples. |
| Config | `python-dotenv` | `.env` gitignored and excluded from the zip. |

Tools are plain Python functions, independent of the orchestration framework, so the loop can be swapped without touching them.

### 6.2 Per-case flow

1. **Retrieve.** The agent calls read-only tools. Every tool takes `case_id`/`scope_id` and applies `as_of` internally, so no path can read past the cutoff. Tools return pre-computed, compact metrics and a separate `pending` bucket.
2. **Inspect (when needed).** Media tools run only when a creative detail could change the decision: image details, copy lines, or video segments. Frames are extracted at exact timestamps, resized, and sent to a vision-capable model. Results are cached by content hash.
3. **Propose.** The agent calls `propose_plan` with allocations, creative recommendations, comparisons, evidence references and rationale.
4. **Verify and repair.** `propose_plan` runs the verifier and returns either *accepted* or an exact list of violations. The agent repairs and resubmits, at most 3 attempts.
5. **Fallback.** If still rejected, write an all-unallocated plan with an explanation, so every case has a valid row.
6. **Checkpoint.** Append the finished row and its trace to a JSONL file. A rerun skips completed cases.

### 6.3 Tools (thin, read-only)

`get_brief`, `get_scopes_and_limits`, `get_performance`, `get_secondary`, `get_funnel`, `get_ab_tests`, `get_video_segments`, `get_peer_comparability`, `inspect_image`, `inspect_video_segment`, `propose_plan`. Final names follow the real schema.

### 6.4 Model roles

Configured by env or config file, never hardcoded: `AGENT_MODEL` (tool calling), `VISION_MODEL` (image/video, ideally the same model if it supports tools and images), and an optional `FALLBACK_MODEL`. For the final run, **one primary model per role**; the model actually served is logged per call.

### 6.5 Verifier checks (deterministic)

- Allocations plus unallocated equal `budget_usd` to the cent.
- Per-scope and per-ad caps respected; only eligible scopes funded.
- No evidence dated after `as_of` used as confirmed.
- Secondary limit holds for every funded placement.
- Every ID in `evidence_refs_json` exists in the databases.
- Cited timestamps fall inside real segment ranges.
- Test cost equals both arms plus one-time fees; timeline includes delivery and reporting time when a date is given.
- Every JSON column parses to an array of objects matching its schema.

### 6.6 Trace schema

Per case, written alongside the row: tool calls (name, args, result hash), scopes and IDs touched, cutoff applied, models and token counts per call, repair attempts, verifier outcome. The evaluator reads this trace; design it before the agent.

## 7. Evaluator

Runs over every scored case and writes one verdict per `case_id` in `evaluation/evaluation.md`.

| Dimension | Question | Method |
| --- | --- | --- |
| Evidence | Right brief and records, right scope, evidence at cutoff only? | Deterministic, from the trace |
| Reasoning | Metrics computed from the right records? Creative claims supported? Test design answers the client's question, with cost and timing? | Deterministic recomputation; LLM judge only for creative claims and test rationale, on a bounded subset |
| Decision | Follows objective; respects eligibility, budget, caps, secondary limit? | Deterministic |

The evaluator is independent of the agent's own verifier code path, so it can catch verifier bugs. Use `sample_output.csv` to develop checks on structure and constraints, not to match prose.

## 8. Token usage and cost report

`evaluation/usage_report.md` from the final full run only: providers and models used, number of calls, input and output tokens, total and per-request averages (over the number of requests in the run), estimated total and per-request cost, per-model breakdowns if more than one model. Token counts come from the API's usage field; any estimate is labeled. NIM usage is free, so report actual cost as $0 and add a clearly labeled list-price-equivalent estimate with the price table and source stated.

## 9. Gates and risks

### Gate 0: smoke test (about 30 minutes, before any application code)

1. `GET /v1/models`; choose the tool-calling and vision models.
2. One tool-call round trip with `tool_calls` populated.
3. One structured output validated by Pydantic.
4. One base64 JPEG request; one `video_url` or `audio_url` request if needed.
5. A burst test to see 429 behavior; read the quota on the NVIDIA account page.
6. Pydantic AI against the same endpoint; otherwise fall back to the raw loop.
7. One frame extracted at a known timestamp.

### Risk register

| Risk | Impact | Mitigation |
| --- | --- | --- |
| NIM free tier is a credit allowance, not a rate limit (sources conflict: \~1,000 credits vs \~40 RPM) | \~3,000 calls could exhaust credits | Check the account at Gate 0; cut calls per case; cache; use a small model for simple cases; add a second provider only if rules allow |
| Hosted NIM lacks tool calling or vision on the chosen model | Agent loop fails | Gate 0 picks models empirically; Pydantic AI fallback to raw loop; a model with both capabilities preferred |
| Tool calls returned as text instead of `tool_calls` | Silent loop failure | Detect and repair; one retry; verifier fallback row |
| \~40 RPM at 3,000 calls | \~75 to 100 minutes per full run | Global limiter at \~30 RPM, 3 to 4 concurrent cases, checkpointing, start the full run early |
| Valid but suboptimal plans from the model | Lower score | Pre-ranked metrics from tools, explicit objective in the prompt, repair loop on violations, test two candidate models on the samples |
| Bundled ffmpeg lacks a codec in `media/` | Video inspection fails | Test one file per codec at Gate 0; allow `IMAGEIO_FFMPEG_EXE` override |
| Free-tier data-use terms | Compliance | Read NVIDIA's terms and the challenge rules before sending data |
| Secrets or datasets leak into the zip | Disqualification risk | Explicit zip allowlist; inspect the archive contents before upload |

## 10. Phases

| Phase | Work | Exit criterion |
| --- | --- | --- |
| 0 | Gate 0 smoke test; schema audit (`PRAGMA table_info`, sample rows, JSON field guide, `sample_output.csv`); settle open questions (§12) | Models chosen; real column names known |
| 1 | `schemas.py`, `db.py` (read-only, `as_of` enforced), `guardrails.py` (verifier), unit and property tests | Verifier passes tests on constructed cases |
| 2 | Tools, `propose_plan`, trace schema; **tracer case** end to end on one sample | One sample row produced and verified |
| 3 | All 37 samples; evaluator deterministic checks; media tools | 37 rows valid; zero verifier failures |
| 4 | Tune prompts and tools on sample failures; model comparison | Sample pass rate stable |
| 5 | Full 500-row run with checkpointing; evaluator run; usage report | 500 valid rows, `evaluation.md`, `usage_report.md` |
| 6 | Packaging, zip inspection, transcript/trace archive, interview prep | Clean `code.zip`; decision log rehearsed |

Protect the end of the window: finish the full run with margin for one retry before packaging. Per the earlier PRD, the build window ends 2026-12-13 12:30 UTC and the AI interview closes at 13:30 UTC; **confirm these on the challenge page**.

## 11. Acceptance criteria

- All 37 samples run end to end and pass the verifier with no violations.
- `output.csv` contains all 500 `case_id`s; every `*_json` cell parses; `sum(allocations) + unallocated == budget_usd` exactly for every row.
- No row uses data after its `as_of` as confirmed evidence.
- No `case_id`-specific branching in the code.
- `evaluation/evaluation.md` has one verdict per scored `case_id`.
- `evaluation/usage_report.md` matches the final run's call log.
- `code.zip` contains no secrets, venv, datasets or generated output.
- Author can explain, in the interview: why a model-driven loop with a code verifier, why NIM, why `mode=ro`, how `as_of` is enforced, how test cost and timing are checked, and what the verifier fails to catch.

## 12. Open questions (resolve in Phase 0)

1. Exact column names and enum values across the eight databases and the JSON field guide.
2. Working-directory and entry-point expectations (repo root vs `code/`).
3. Expected name and structure of the transcript/trace archive alongside `code.zip` and `output.csv`.
4. Which hosted NIM models support tools and vision, and the account's actual quota model.
5. Whether the challenge restricts sending the data to third-party model providers.
6. Whether `media/` includes audio, and whether any creative decision depends on audio-only content.

## 13. Repository layout

```text
revshield/
├── pyproject.toml
├── uv.lock
├── README.md
├── src/revshield/
│   ├── config.py        # paths, model roles, env loading
│   ├── schemas.py       # Pydantic models: output columns, tool I/O, trace
│   ├── db.py            # read-only sqlite, as_of enforcement
│   ├── metrics.py       # funnel, primary/secondary, benchmark and A/B checks
│   ├── tools.py         # agent-facing tool functions
│   ├── media.py         # ffmpeg frames, Pillow resize, OpenCV selection
│   ├── verifier.py      # deterministic plan checks
│   ├── agent.py         # model loop, repair, fallback
│   ├── runner.py        # batch run, limiter, cache, checkpoints
│   ├── evaluator.py     # evaluation.md
│   └── usage_report.py  # usage_report.md from call log
├── tests/
│   ├── test_verifier.py
│   ├── test_properties.py   # hypothesis invariants
│   ├── test_schemas.py      # contract vs sample_output.csv
│   └── test_sample_run.py
├── evaluation/
└── .gitignore
```
