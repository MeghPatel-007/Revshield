# Contributing to revshield

Thanks for taking a look. revshield is a Python CLI that plans campaign budget allocations with a model-driven tool loop gated by a deterministic verifier; the bar for a change is that every number in a plan stays recomputable from evidence at the case cutoff.

## Before you start

1. Read [README.md](README.md) for setup and the domain rules. Use the glossary terms there (Case, Scope, Delivery, Qualifying outcome, Confirmed, Pending) in code and commit messages.
2. Read the module you are touching end to end: `src/revshield/db.py` (data access), `metrics.py` (all metric math), `verifier.py` (hard limits), `agent.py` (model loop and fallback chain), `tools.py` (agent-facing reads), `media.py` (frame inspection).
3. Check the issue or requirement the change serves before changing behavior.

## Scope boundaries

These are deliberate, not missing features. Do not add them without a decision record:

- No LLM-written SQL and no model arithmetic: code computes every number; the model only proposes plans.
- No `case_id`-specific branching anywhere in `src/revshield/`.
- Tools are read-only (`mode=ro`) and enforce the case `as_of` cutoff internally; pending evidence is never presented as confirmed.
- Money is `Decimal` end to end; floats never touch allocations, budgets, caps, or metrics.
- The challenge dataset and `media/` are never committed; code reads them from a local dataset directory.

## Development workflow

```bash
uv sync
uv run pytest -q
```

Run the full suite before opening a pull request. Everything runs locally against a dataset directory; no test calls a model API.

Quick smoke of the runner without a key is not possible by design: `main.py` refuses to start without `NVIDIA_API_KEY` in the environment or `.env`. For a one-case live run:

```bash
uv run python main.py --requests sample_marketing_requests.csv --cases case_02 --output /tmp/one.csv --checkpoint /tmp/one.jsonl
```

## Commit messages

Conventional Commits, one logical change per commit, each independently revertible. Keep a change and its tests in the same commit.

```
feat(verifier): reject null-primary funding
fix(db): thread-local sqlite connections
docs: describe fallback chain in README
```

## Pull requests

- Describe the user-visible change and the requirement or issue it serves.
- State what you verified, with the commands you ran.
- Keep unrelated refactors out of the diff.
- Add or update tests for new branches, parsers, money-like math, and verifier rules.
- Match the existing structure: domain math in `metrics.py`, hard limits in `verifier.py`, data access in `db.py`, model orchestration in `agent.py`, external media/model calls behind `media.py` and the Pydantic AI model seam in `config.py`.

## Code style

- Type hints on public functions; Pydantic models for anything crossing the model boundary (plan proposals, CSV rows, tool IO).
- Comments explain why, not what. Keep existing comments unless the change makes them wrong.
- No new dependency for a few lines of stdlib work; add parsing, money, or media helpers locally first.

## Reporting bugs and security issues

Open a GitHub issue for defects and feature requests. For security problems, follow [SECURITY.md](SECURITY.md) instead of filing a public issue.

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
