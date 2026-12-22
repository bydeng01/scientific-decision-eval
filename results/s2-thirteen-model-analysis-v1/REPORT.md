# Model comparison

The paper compares 12 configurations on ten cases, each with two Choices.
Jev and five other configurations answered all 20 Choices correctly in all
five repetitions. Jev had the lowest median latency and mean known cost per
successful response.

## Results

Missing responses receive no credit. Downstream accuracy requires every
scientific output to match the reference. Joint accuracy also requires both
Choices to be correct. These two measures agree on every request in this sample.

| Model | Returned /50 | Semantic /100 | Downstream /50 | Label /50 | Reasoning tokens | Median (s) | p95 (s) | Cost ($/1,000) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jev 1.13 | 50 | 100 | 50 | 50 | unreported | 0.335 | 0.442 | 0.0595 (r) |
| GPT-5.6 Luna | 50 | 99 | 49 | 50 | 32 | 1.509 | 2.753 | 0.2025 (e) |
| GPT-5.6 Terra | 49 | 98 | 49 | 49 | 0 | 1.166 | 2.147 | 1.5391 (e) |
| GPT-5.6 Sol | 50 | 100 | 50 | 50 | 0 | 1.385 | 2.370 | 3.0470 (e) |
| GPT-6 Astra | 50 | 100 | 50 | 50 | 0 | 2.384 | 4.418 | 7.6174 (e) |
| Claude Sonnet 5 | 50 | 100 | 50 | 50 | 0 | 2.162 | 5.422 | 4.2502 (e) |
| Claude Opus 5 | 50 | 100 | 50 | 50 | 0 | 3.237 | 3.967 | 10.6965 (e) |
| Qwen3.8 Flash | 42 | 83 | 41 | 42 | 636 | 14.182 | 34.320 | 0.4013 (r) |
| Qwen3.8 Max 0902 | 50 | 95 | 45 | 50 | 521 | 14.236 | 21.393 | 4.8302 (r) |
| DeepSeek V4.1 Flash | 48 | 96 | 48 | 48 | 370 | 5.449 | 8.821 | 0.3508 (r) |
| DeepSeek V4 Pro 0813 | 49 | 98 | 49 | 49 | 429 | 7.569 | 10.086 | 3.4299 (r) |
| Kimi K3 | 50 | 100 | 50 | 50 | 244 | 11.116 | 25.744 | 5.4663 (r) |

Latency, reasoning tokens and cost use successful responses. Reasoning tokens
are medians. The 95th percentile of latency uses the nearest rank. Costs per
1,000 responses use reported charges (`r`) or estimates from token usage and
recorded prices (`e`). They exclude data preparation and unknown charges for
failed requests.

Of 600 planned requests, 588 returned answers. Rate limits
blocked 11 requests, and one Terra request was interrupted. The paper
excludes GLM-5.3-Flash because rate limits blocked 41 of
its 50 requests.

## Seven errors on the same Choice

All seven wrong selections concerned B002-Q01. The reference
`shared_then_separate` gives one independent culture for series 11a and ten
for series 11. Each wrong selection changed at least one count. The final
claim label remained correct in all seven responses. Each repetition number
links to the original response.

| Model | Repetition | Selected relation | Cultures in 11a | Cultures in 11 |
| --- | --- | --- | --- | --- |
| GPT-5.6 Luna | [2](../../results/s2-execution-live-v1/attempts/r02-B002-luna/receipt.json) | `separate_then_shared` | 10 | 1 |
| Qwen3.8 Flash | [1](../../results/s2-execution-extension-live-v1/attempts/r01-B002-qwen_flash/receipt.json) | `separate_then_shared` | 10 | 1 |
| Qwen3.8 Max 0902 | [1](../../results/s2-execution-extension-live-v1/attempts/r01-B002-qwen_max/receipt.json) | `both_shared` | 1 | 1 |
| Qwen3.8 Max 0902 | [2](../../results/s2-execution-extension-live-v1/attempts/r02-B002-qwen_max/receipt.json) | `both_shared` | 1 | 1 |
| Qwen3.8 Max 0902 | [3](../../results/s2-execution-extension-live-v1/attempts/r03-B002-qwen_max/receipt.json) | `separate_then_shared` | 10 | 1 |
| Qwen3.8 Max 0902 | [4](../../results/s2-execution-extension-live-v1/attempts/r04-B002-qwen_max/receipt.json) | `both_separate` | 10 | 10 |
| Qwen3.8 Max 0902 | [5](../../results/s2-execution-extension-live-v1/attempts/r05-B002-qwen_max/receipt.json) | `separate_then_shared` | 10 | 1 |

## Scope and data

All ten reference labels are `inconsistent`. For each case, we used the same
evidence and candidate relations in all five repetitions. We ran the
configurations in three batches at different times, with serial requests and
no retries or provider fallback.

One author reviewed all reference answers. An [additional source check](../../development/s2-execution-v1/COVERAGE.md)
covered 14 of the 20 Choices answered by models. E004, E005 and E009 fall outside
that subset.

The [scores](summary.json), [requests](requests.json), [Choices](choices.json)
and [scientific outputs](outcomes.json) include all 13 configurations.
See the [reproduction guide](../../REPRODUCING.md) for offline checks.
