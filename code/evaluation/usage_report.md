# Token Usage and Cost Analysis

Final full-dataset run checkpoint: `checkpoint-marketing_requests.jsonl` (500 cases recorded).
Provider: NVIDIA NIM (OpenAI-compatible endpoint `https://integrate.api.nvidia.com/v1`).
Token counts come from the API `usage` field in per-case traces; vision calls use the OpenAI client's usage object. No estimates.

## Totals

- Requests in run: 500
- Model calls (agent requests + vision calls): 2838
- Input tokens: 16283486
- Output tokens: 2716921
- Total tokens: 19000407
- Average tokens per request: 38000.8
- Average calls per request: 5.68

## Per-model breakdown

| Model | Agent requests | Vision calls | Input tokens | Output tokens | Accepted plans |
| --- | --- | --- | --- | --- | --- |
| moonshotai/kimi-k3.1-pro | 61 | 0 | 283807 | 71168 | 15 |
| nvidia/nemotron-3-ultra-550b-a55b | 865 | 1 | 4595097 | 655563 | 158 |
| nvidia/nemotron-3.5-lightning-30b-a3b | 1472 | 2 | 8329519 | 1235619 | 198 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 0 | 56 | 19097 | 37787 | 0 |
| z-ai/glm-5.3-flash | 381 | 0 | 3055966 | 716784 | 37 |

## Cost

- Actual cost: **$0** (NVIDIA NIM free-tier usage; no paid API spend).
- Per-request estimated cost: **$0** actual.
- List-price-equivalent estimate: not computable from a published price table. Source checked: NIM `GET /v1/models` response for this account carries no pricing fields for these deployment IDs, and no per-token list price for them is published in the NIM catalog consulted during the run. Equivalent spend is therefore reported as token counts above, without inventing prices.
