"""Recompute latency, usage and cost from the saved model responses, offline."""
import argparse
from collections import Counter
from decimal import Decimal
import json
import math
from pathlib import Path
import socket
import statistics
import subprocess
import sys

from verify_paper_metrics import PAPER_MODELS
from verify_release import COHORTS, ROOT, blocked, read

ANALYSIS = ROOT / 'results/s2-thirteen-model-analysis-v1'
TOKEN_FIELDS = ('input_tokens', 'output_tokens', 'cached_input_tokens',
                'cache_write_tokens', 'reasoning_or_thinking_tokens')


def resources(model, receipt):
    """Read raw usage; reported charges take precedence over token-price estimates."""
    obj = json.loads(receipt['raw_body']) if receipt['raw_body'] else {}
    usage = obj.get('usage') or {}
    chat = model['provider'] == 'openrouter_chat'
    inp = usage.get('prompt_tokens' if chat else 'input_tokens')
    out = usage.get('completion_tokens' if chat else 'output_tokens')
    details = usage.get('prompt_tokens_details' if chat else 'input_tokens_details') or {}
    output_details = usage.get('completion_tokens_details' if chat else 'output_tokens_details') or {}
    cached = usage.get('cache_read_input_tokens', details.get('cached_tokens'))
    written = usage.get('cache_creation_input_tokens',
                        details.get('cache_write_tokens', details.get('cache_creation_tokens')))
    thinking = output_details.get('reasoning_tokens', output_details.get('thinking_tokens'))
    for value in (inp, out, cached, written, thinking):
        assert value is None or (type(value) is int and value >= 0)
    assert thinking is None or (out is not None and thinking <= out)
    price = {key: Decimal(str(value)) for key, value in model['usd_per_million'].items()}
    estimate = None
    if inp is not None and out is not None:
        if model['provider'] == 'openrouter':
            estimate = inp * price['input'] + out * price['output']
        elif cached is not None and written is not None:
            # Anthropic reports ordinary input separately; the other interfaces
            # include cached and cache-write quantities in their input totals.
            if model['provider'] == 'anthropic':
                ordinary = inp
            else:
                assert cached + written <= inp
                ordinary = inp - cached - written
            assert written == 0 or 'cache_write' in price
            estimate = (ordinary * price['input'] + cached * price['cached_input']
                        + written * price.get('cache_write', Decimal(0)) + out * price['output'])
    estimate = float(estimate / Decimal(1000000)) if estimate is not None else None
    reported = usage.get('cost')
    assert reported is None or (type(reported) in (int, float) and math.isfinite(reported) and reported >= 0)
    metadata = (obj.get('error') or {}).get('metadata') or {}
    return {'input_tokens': inp, 'output_tokens': out, 'cached_input_tokens': cached,
            'cache_write_tokens': written, 'reasoning_or_thinking_tokens': thinking,
            'reported_cost_usd': reported, 'usage_estimate_usd': estimate,
            'selected_cost_usd': reported if reported is not None else estimate,
            'selected_cost_basis': 'server_reported' if reported is not None else
                'saved_usage_price_estimate' if estimate is not None else 'unknown',
            'latency_seconds': receipt['latency_seconds'],
            'error_provider': metadata.get('provider_name'),
            'limit_source': metadata.get('limit_source')}


def aggregate(values):
    known = [value for value in values if value is not None]
    subtotal = sum(known) if known else None
    return {'known_subtotal': subtotal, 'known_records': len(known),
            'missing_records': len(values) - len(known),
            'total': subtotal if len(known) == len(values) else None}


def latency(values):
    known = sorted(value for value in values if value is not None)
    return {'known_records': len(known), 'missing_records': len(values) - len(known),
            'sum': sum(known), 'median': statistics.median(known) if known else None,
            'p95_nearest_rank': known[math.ceil(.95 * len(known)) - 1] if known else None}


def successful_metrics(rows):
    successful = [row for row in rows if row['status'] == 'complete']
    costs = [row['selected_cost_usd'] for row in successful if row['selected_cost_usd'] is not None]
    reasoning = [row['reasoning_or_thinking_tokens'] for row in successful
                 if row['reasoning_or_thinking_tokens'] is not None]
    times = latency([row['latency_seconds'] for row in successful])
    return {'successful_requests': len(successful),
            'median_latency_seconds': times['median'], 'p95_latency_seconds': times['p95_nearest_rank'],
            'known_mean_cost_usd': sum(costs) / len(costs) if costs else None,
            'known_cost_responses': len(costs),
            'median_reasoning_tokens': statistics.median(reasoning) if reasoning else None,
            'reasoning_reported_responses': len(reasoning)}


def model_summary(rows):
    successful = [row for row in rows if row['status'] == 'complete']
    return {'planned_requests': len(rows), 'successful_requests': len(successful),
            'failed_requests': len(rows) - len(successful),
            'latency_all_terminal': latency([row['latency_seconds'] for row in rows]),
            'latency_successful': latency([row['latency_seconds'] for row in successful]),
            'latency_failed': latency([row['latency_seconds'] for row in rows if row['status'] != 'complete']),
            'resources': {key: aggregate([row[key] for row in rows]) for key in TOKEN_FIELDS},
            'cost': {'server_reported': aggregate([row['reported_cost_usd'] for row in rows]),
                     'usage_estimate': aggregate([row['usage_estimate_usd'] for row in rows]),
                     'selected_reported_else_estimated': aggregate([row['selected_cost_usd'] for row in rows]),
                     'selected_basis_counts': dict(Counter(row['selected_cost_basis'] for row in rows)),
                     'unknown_job_ids': [row['job_id'] for row in rows if row['selected_cost_usd'] is None],
                     'known_cost_per_successful_request': successful_metrics(rows)['known_mean_cost_usd'],
                     'billed_invoice_total_usd': None}}


def compare(actual, expected, context):
    """Compare measured fields while allowing floating-point summation roundoff."""
    if isinstance(actual, dict):
        assert isinstance(expected, dict), context
        for key, value in actual.items():
            assert key in expected, f'{context}.{key} missing'
            compare(value, expected[key], f'{context}.{key}')
    elif isinstance(actual, float):
        assert type(expected) in (int, float) and math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12), context
    else:
        assert type(actual) is type(expected) and actual == expected, context


def verify_cohort(name):
    package, directory = COHORTS[name]
    sys.path.insert(0, str(ROOT / 'development' / package))
    import run
    import providers

    socket.socket = socket.create_connection = blocked
    run.http_transport = providers.http_transport = blocked
    path = ROOT / 'results' / directory
    config, groups, plan = (read(path / f'{item}.json') for item in ('config', 'inputs', 'plan'))
    assert plan == run.matrix(groups, config), 'Request assembly changed'
    records = run.validate_attempts(path)
    assert {row['job_id'] for row in records} == {job['job_id'] for job in plan['jobs']}, 'Incomplete requests'
    models = {model['id']: model for model in config['models']}
    rows = []
    for row in records:
        assert not row['simulated'], 'Expected recorded model responses'
        receipt = read(path / 'attempts' / row['job_id'] / 'receipt.json')
        rows.append({'model_id': row['model_id'], 'job_id': row['job_id'], 'status': row['status'],
                     **resources(models[row['model_id']], receipt)})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cohort', choices=COHORTS, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.cohort:
        print(json.dumps(verify_cohort(args.cohort)))
        return
    rows = []
    for name in COHORTS:
        result = subprocess.run([sys.executable, '-B', str(Path(__file__).resolve()), '--cohort', name],
                                check=True, capture_output=True, text=True)
        rows.extend(json.loads(result.stdout))
    saved = read(ANALYSIS / 'summary.json')['models']
    saved_rows = read(ANALYSIS / 'requests.json')
    expected = {row['job_id']: row for row in saved_rows}
    assert len(rows) == len(expected) == len(saved_rows) == 650
    assert {row['job_id'] for row in rows} == set(expected)
    assert {row['model_id'] for row in rows} == set(saved) == set(PAPER_MODELS) | {'glm_flash'}
    for row in rows:
        compare(row, expected[row['job_id']], row['job_id'])
    metrics = {}
    for model_id in saved:
        model_rows = [row for row in rows if row['model_id'] == model_id]
        assert len(model_rows) == 50
        compare(model_summary(model_rows), saved[model_id], model_id)
        metrics[model_id] = successful_metrics(model_rows)
        compare(metrics[model_id], successful_metrics([row for row in saved_rows if row['model_id'] == model_id]), model_id)
    print(json.dumps({'status': 'passed', 'requests_reparsed': len(rows), 'models_verified': len(metrics),
                      'paper_models': {model_id: metrics[model_id] for model_id in PAPER_MODELS},
                      'additional_models': {'glm_flash': metrics['glm_flash']},
                      'network_calls': 0, 'result_files_written': 0}, indent=2))


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as exc:
        raise SystemExit((exc.stdout or '') + (exc.stderr or ''))
