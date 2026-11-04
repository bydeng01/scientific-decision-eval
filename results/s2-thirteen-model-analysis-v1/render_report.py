"""Render the model comparison and error tables from saved results."""
import argparse
import json
from pathlib import Path
import statistics

HERE = Path(__file__).resolve().parent
S = json.loads((HERE / 'summary.json').read_text())
REQUESTS = json.loads((HERE / 'requests.json').read_text())
CHOICES = json.loads((HERE / 'choices.json').read_text())
OUTCOMES = json.loads((HERE / 'outcomes.json').read_text())
ORDER = ['jev', 'luna', 'terra', 'sol', 'astra', 'sonnet', 'opus5',
         'qwen_flash', 'qwen_max', 'deepseek_flash', 'deepseek_pro', 'kimi_k3']
NAMES = dict(zip(ORDER, ['Jev 1.13', 'GPT-5.6 Luna', 'GPT-5.6 Terra', 'GPT-5.6 Sol',
    'GPT-6 Astra', 'Claude Sonnet 5', 'Claude Opus 5', 'Qwen3.8 Flash',
    'Qwen3.8 Max 0902', 'DeepSeek V4.1 Flash', 'DeepSeek V4 Pro 0813', 'Kimi K3']))
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true', help='Check the Markdown without writing files.')
args = parser.parse_args()


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
        '| ' + ' | '.join(['---'] * len(headers)) + ' |'] +
        ['| ' + ' | '.join(map(str, row)) + ' |' for row in rows])


def write(name, value):
    path = HERE / name
    if args.check:
        assert path.read_text() == value, f'Regenerate {name} with {Path(__file__).name}'
    else:
        path.write_text(value)


rows = []
for mid in ORDER:
    model = S['models'][mid]
    reasoning = [r['reasoning_or_thinking_tokens'] for r in REQUESTS
                 if r['model_id'] == mid and r['status'] == 'complete'
                 and r['reasoning_or_thinking_tokens'] is not None]
    basis = 'r' if model['cost']['server_reported']['known_records'] else 'e'
    rows.append([NAMES[mid], model['successful_requests'],
        model['semantic_fixed']['correct'], model['model_dependent_outcomes_exact']['correct'],
        model['model_dependent_labels_exact']['correct'],
        f'{statistics.median(reasoning):.0f}' if reasoning else 'unreported',
        f"{model['latency_successful']['median']:.3f}",
        f"{model['latency_successful']['p95_nearest_rank']:.3f}",
        f"{1000 * model['cost']['known_cost_per_successful_request']:.4f} ({basis})"])

report = """# Model comparison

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

""" + table(['Model', 'Returned /50', 'Semantic /100', 'Downstream /50',
    'Label /50', 'Reasoning tokens', 'Median (s)', 'p95 (s)', 'Cost ($/1,000)'], rows) + """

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
"""
write('REPORT.md', report)

semantic = [c for c in CHOICES if c['category'] == 'semantic_error']
errors = []
for c in semantic:
    o = next(o for o in OUTCOMES if o['job_id'] == c['job_id'])
    req = next(r for r in REQUESTS if r['job_id'] == c['job_id'])
    errors.append([f"[{c['job_id']}](../../{req['receipt_path']})", c['question_id'], c['reference'], c['prediction'], o['exact'], o['label_exact']])
failed = []
for r in REQUESTS:
    if r['status'] != 'complete':
        failed.append([f"[{r['job_id']}](../../{r['receipt_path']})", r['http_status'] if r['http_status'] is not None else 'unknown', r['transport_error'] or r['limit_source'] or '; '.join(sorted(set(r['errors'].values()))), 'unknown'])
write('ERRORS.md', '''# S2 semantic and operational exceptions

All seven known semantic errors concern B002-Q01. The reference `shared_then_separate` maps culture growth histories to 11a:1 and 11:10. The wrong answers change these counts; B002-Q02 remains `clonal_descendants`, mutation origins remain null, colony totals remain 514 and 624, and the final label remains inconsistent. These are seven responses to one unique scientific Choice.

''' + table(['Attempt', 'Choice', 'Reference', 'Prediction', 'Full output exact', 'Label exact'], errors) + '''

The following 53 operational exceptions account for 106 absent semantic answers. Terra's interruption has unknown server completion. The other 52 records are received HTTP 429s, including 41 GLM/Fireworks failures. No absent answer is classified as a semantic mistake or converted into `not_stated`. Saved rate-limit metadata describes the service response; it is not an independent upstream diagnosis. Costs remain unknown.

''' + table(['Attempt', 'HTTP', 'Saved error or limit source', 'Cost'], failed) + '\n\nThere are no format/contract errors or missing answer fields in the 597 HTTP 200 responses. Complete actual/reference projections are in [outcomes.json](outcomes.json).\n')
