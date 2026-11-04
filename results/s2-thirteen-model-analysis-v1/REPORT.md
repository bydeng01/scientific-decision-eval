# Model comparison

The paper compares twelve configurations on twenty Choices in ten scientific
cases, repeated five times. Jev and five other configurations answered every
Choice correctly. Jev had the lowest observed median latency and known mean
cost among successful responses.

## Paper results

Correctness uses all planned requests; missing responses receive no credit.
Downstream and joint correctness coincide on these saved responses. Latency,
reasoning tokens and cost describe successful responses. Cost is the known mean
per 1,000 responses: `r` denotes reported charges and `e` denotes estimates from
saved usage and prices. Reasoning tokens are medians; p95 latency uses nearest rank.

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

All ten reference claim labels are `inconsistent`. The substantive comparison
therefore uses the selected relations and downstream quantities. Seven wrong
selections by Luna, Qwen Flash and Qwen Max changed the culture counts in B002
while leaving its final label correct. [ERRORS.md](ERRORS.md) identifies these
responses and the operational failures.

The results use prepared evidence and fixed candidate relations. Repetitions
reuse the same cases. Requests were serial, with no retries or provider fallback;
the three cohorts ran in separate time windows. Resource figures exclude data
preparation and unmeasured charges for failed requests.

The additional GLM-5.3-Flash run is retained in the data: rate limits prevented
41 of 50 requests from completing, so it was excluded from the paper comparison.
Its nine complete responses had correct semantic answers and downstream outputs.

## Data and reproduction

- [summary.json](summary.json): model scores, repeated-run results and resource summaries.
- [requests.json](requests.json): request-level resources and paths to raw responses.
- [choices.json](choices.json): selected and reference relations, with source-review coverage.
- [outcomes.json](outcomes.json): actual and reference downstream outputs.

The recorded source-review subset covers fourteen of the twenty model-resolved
Choices. E004, E005 and E009 use the prepared development references outside
that subset. Review attribution and scope are documented in the
[case coverage table](../../development/s2-execution-v1/COVERAGE.md).

Recompute the correctness and resource metrics from the repository root:

```sh
python3 -B scripts/verify_paper_metrics.py
python3 -B scripts/verify_paper_resources.py
```

These commands read the original responses and compare the recomputed metrics
with the saved results. To regenerate these Markdown tables, run
`python3 -B results/s2-thirteen-model-analysis-v1/render_report.py`.
