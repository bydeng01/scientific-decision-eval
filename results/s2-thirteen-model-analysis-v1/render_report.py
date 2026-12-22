"""Render the paper results from saved responses and scores."""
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

requests = {row['job_id']: row for row in REQUESTS}
outcomes = {row['job_id']: row for row in OUTCOMES}
errors = []
for choice in CHOICES:
    if choice['model_id'] not in ORDER or choice['category'] != 'semantic_error':
        continue
    job = choice['job_id']
    req = requests[job]
    counts = outcomes[job]['actual']['counts']['growth_histories']
    errors.append([NAMES[choice['model_id']], f"[{req['repeat_number']}](../../{req['receipt_path']})",
                   f"`{choice['prediction']}`", counts['11a'], counts['11']])

paper = [r for r in REQUESTS if r['model_id'] in ORDER]
returned = sum(r['status'] == 'complete' for r in paper)
limited = sum(r['http_status'] == 429 for r in paper)
glm = S['models']['glm_flash']

report = """# Model comparison

The paper compares 12 configurations on ten cases, each with two Choices.
Jev and five other configurations answered all 20 Choices correctly in all
five repetitions. Jev had the lowest median latency and mean known cost per
successful response.

## Results

Missing responses receive no credit. Downstream accuracy requires every
scientific output to match the reference. Joint accuracy also requires both
Choices to be correct. These two measures agree on every request in this sample.

""" + table(['Model', 'Returned /50', 'Semantic /100', 'Downstream /50',
    'Label /50', 'Reasoning tokens', 'Median (s)', 'p95 (s)', 'Cost ($/1,000)'], rows) + f"""

Latency, reasoning tokens and cost use successful responses. Reasoning tokens
are medians. The 95th percentile of latency uses the nearest rank. Costs per
1,000 responses use reported charges (`r`) or estimates from token usage and
recorded prices (`e`). They exclude data preparation and unknown charges for
failed requests.

Of {len(paper)} planned requests, {returned} returned answers. Rate limits
blocked {limited} requests, and one Terra request was interrupted. The paper
excludes GLM-5.3-Flash because rate limits blocked {glm['failed_requests']} of
its {glm['planned_requests']} requests.

## Seven errors on the same Choice

All seven wrong selections concerned B002-Q01. The reference
`shared_then_separate` gives one independent culture for series 11a and ten
for series 11. Each wrong selection changed at least one count. The final
claim label remained correct in all seven responses. Each repetition number
links to the original response.

""" + table(['Model', 'Repetition', 'Selected relation', 'Cultures in 11a', 'Cultures in 11'], errors) + """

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
"""
path = HERE / 'REPORT.md'
if args.check:
    assert path.read_text() == report, f'Regenerate {path.name} with {Path(__file__).name}'
else:
    path.write_text(report)
