# Phase 0 Audit — revshield

Date: 2026-12-12. Read-only audit of `dataset/`. Gate 0 smoke test results in `log.txt` (2026-12-12T15:54:28Z entry).

## Gate 0 verdict (summary)

- NIM endpoint works from Windows native Python. 33 models listed; Google Gemma models return HTTP 404 for this account.
- Tool calling verified on: nemotron-3.5-super-vl-120b-a12b, nemotron-3-nano-omni-30b-a3b-reasoning, mistral-large-4-1t-a52b, minimax-m3.1-flash, kimi-k3.1-pro.
- Structured output: `json_object` + Pydantic validation works; strict `json_schema` works on minimax/mistral. Reasoning models need generous `max_tokens` (empty/truncated content at low caps).
- Vision: base64 JPEG works on super-vl (accurate description + OCR). Recommended roles pending Phase 4 comparison: agent = minimax-m3.1-flash, vision = nemotron-3.5-super-vl-120b-a12b.
- Burst: 12 concurrent requests → 7×200, 5×429. Global limiter + backoff + 3–4 concurrent cases required.
- Pydantic AI v2.81 (`OpenAIChatModel` + `OpenAIProvider`) works against NIM. No raw-loop fallback needed.
- Media: system ffmpeg/ffprobe + Pillow extract frames on Windows. All 28 mp4s are h264, probe failures 0. 60 jpg, 28 mp4, no audio.
- Account quota page unverified (no browser session). Quota model (credits vs RPM) still unknown.

## Schema facts (exact columns)

- `ads`: ad_id, campaign_id, ad_copy, cta, media_path, ad_source (campaign 207 / peer 14), brand.
- `case_scopes` (1239): scope_id, case_id, country, region, audience, platform, channel, device, os, language, age_band, eligible, max_spend_usd.
- `delivery_report` (2155): delivery_id, scope_id, delivery_date, impressions, clicks, interactions, video_starts, spend_usd, ad_id.
- `outcome_reports` (4571): report_id, delivery_id, event (82 distinct), stage (funnel 2289 / outcome 2282), count, reported_on, settles_on, measurement_definition (522 non-null).
- `secondary_reports` (2193): report_id, delivery_id, metric (61 distinct), numerator, denominator (never 0/null), window_days (mostly 3: 1660, 7: 502), reported_on, settles_on.
- `ad_limits` (792): limit_id, scope_id, ad_id, max_spend_usd, remaining_capacity (774 null), effective_on, reported_on, reason.
- `ab_tests` (210 rows, 98 comparisons): comparison_id, arm_id, delivery_id, assignment_method, changed_element, held_fixed, reported_on (max 2026-12-17).
- `video_segment_metrics` (594 rows, 270 deliveries): segment_report_id, delivery_id, segment_start_ms, segment_end_ms, playbacks_at_start, playbacks_at_end, cta_clicks, reported_on.

## Requests

- 500 scored: objectives cost_per_outcome 418, net_value 52, max_confirmed_outcomes 30. Secondary operators `<=` 490, `>=` 10. Budgets all integers. `decision_deadline` = `as_of` + 2–4 days.
- `outcome_value_usd` filled only 36/500 (42.0 ×18, 26.0 ×18). `incentive_cost_usd` filled 10/500 (0.55–3.00). Remaining net_value cases take unit value from question text.
- Question patterns (500): `creative` 249, `test` 150, `$` 146, `A/B` 55, `peer|benchmark` 57, ISO dates 24, `deadline` 43, `fee` 6, `video` 12, `image|photo` 35, `%` 51.

## Sample output conventions (37)

- `decision_metrics_json`: primary name equals objective; units USD (cost_per_outcome, net_value) / count (max_confirmed_outcomes). 266/270 entries carry `spend_usd` + `qualifying_outcomes` extra fields (case_01's 4 entries omit them). All 270 primaries confirmed non-null; no zero-outcome precedent.
- Secondary statuses in samples: confirmed pass/fail and pending (`value: null`, `meets_limit: null`). Pending secondary is never funded (case_13 funds nothing).
- `comparisons_json`: analyzed ×2 (6 keys), proposed bare ×5, proposed with `estimated_cost_usd`/`available_for_test_usd`/`fits_budget` ×2. No sample uses `fits_deadline`.
- `creative_recommendations_json`: key sets vary; `ad_variant_id`, `element`, `proposed_change` always present; `reference`, `reason`, `source_id` optional.
- `evidence_refs_json`: every sample cites its own `case_id` first-class; then outcome-report (269), secondary-report (270), delivery (78), scope (67), ad (15), ad-limit (10), ab-test (2), video-segment (4).
- All sample allocations and unallocated amounts are integers.

## Quirks Phase 1 must handle

1. **Outcome snapshots**: multiple `outcome_reports` rows per (delivery, event), sometimes decreasing counts (case_76 delivery_850: 288 on 2026-12-03, 128 on 2026-12-12). Working hypothesis: latest `reported_on <= as_of` (settled) row is the count, not a sum. Verify against sample goldens before locking.
2. **`>=` share secondaries are sparse**: the 10 scored `>=` cases use share metrics present only on some deliveries (e.g. case_76: 90/108 fail, 97/110 pass vs ≥88, third delivery missing the share row → unavailable). 52/2110 in-case deliveries lack the request's secondary metric entirely.
3. **Ad-limit versions**: 792 rows / 424 distinct (scope, ad) pairs; duplicates reissue the same cap at later dates. Working rule: latest `reported_on <= as_of` applicable row wins.
4. **Orphan scopes**: 45 `case_scopes` rows have null `case_id` and null `eligible` (peer pool). Real cases have 1–4 scopes. Tools keyed by case scopes naturally exclude orphans.
5. **Null caps**: `case_scopes.max_spend_usd` null on 593 rows = uncapped by scope (ad limits and request budget still bind). `eligible` null only on orphans; in-case scopes are 0/1.
6. **Briefs state no unit values**: no `$` value lines in campaign briefs. Unit value sources, in precedence order: question text, `outcome_value_usd`, then spend-derived checks only.

## Phase 0 exit

Models empirically shortlisted (Gate 0), real columns known, sample conventions mapped, quirks listed with hypotheses to verify in Phase 1 against the 37 goldens. Next: Phase 1 (`schemas.py`, `db.py`, `metrics.py`, `verifier.py`, tests).
