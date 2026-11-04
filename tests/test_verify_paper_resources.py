"""Resource accounting follows provider conventions and preserves missing values."""
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from verify_paper_resources import aggregate, compare, latency, resources, successful_metrics


def receipt(usage=None):
    return {'raw_body': json.dumps({'usage': usage}) if usage is not None else None,
            'latency_seconds': 1.0}


def model(provider='openai'):
    return {'provider': provider, 'usd_per_million': {
        'input': 2, 'cached_input': .2, 'cache_write': 2.5, 'output': 12}}


def test_missing_usage_and_observed_zero_remain_distinct():
    result = resources(model(), receipt())
    assert all(result[key] is None for key in ('input_tokens', 'output_tokens', 'reasoning_or_thinking_tokens',
                                              'reported_cost_usd', 'usage_estimate_usd', 'selected_cost_usd'))
    assert result['selected_cost_basis'] == 'unknown'
    assert aggregate([None, None]) == {'known_subtotal': None, 'known_records': 0, 'missing_records': 2, 'total': None}
    assert aggregate([0, None]) == {'known_subtotal': 0, 'known_records': 1, 'missing_records': 1, 'total': None}
    assert aggregate([0, 0])['total'] == 0


def test_openai_cache_is_included_in_input_and_reasoning_in_output():
    usage = {'input_tokens': 1000, 'output_tokens': 50,
             'input_tokens_details': {'cached_tokens': 400, 'cache_write_tokens': 100},
             'output_tokens_details': {'reasoning_tokens': 20}}
    result = resources(model(), receipt(usage))
    assert result['usage_estimate_usd'] == pytest.approx((500 * 2 + 400 * .2 + 100 * 2.5 + 50 * 12) / 1e6)
    assert result['reasoning_or_thinking_tokens'] == 20


def test_anthropic_cache_is_additional_to_ordinary_input():
    usage = {'input_tokens': 1000, 'output_tokens': 50, 'cache_read_input_tokens': 400,
             'cache_creation_input_tokens': 100, 'output_tokens_details': {'thinking_tokens': 20}}
    result = resources(model('anthropic'), receipt(usage))
    assert result['usage_estimate_usd'] == pytest.approx((1000 * 2 + 400 * .2 + 100 * 2.5 + 50 * 12) / 1e6)
    assert result['cache_write_tokens'] == 100
    assert result['reasoning_or_thinking_tokens'] == 20


def test_chat_usage_can_have_zero_writes_without_a_write_price():
    configuration = model('openrouter_chat')
    del configuration['usd_per_million']['cache_write']
    usage = {'prompt_tokens': 1000, 'completion_tokens': 50,
             'prompt_tokens_details': {'cached_tokens': 400, 'cache_write_tokens': 0},
             'completion_tokens_details': {'reasoning_tokens': 20}}
    result = resources(configuration, receipt(usage))
    assert result['usage_estimate_usd'] == pytest.approx((600 * 2 + 400 * .2 + 50 * 12) / 1e6)
    usage['prompt_tokens_details']['cache_write_tokens'] = 1
    with pytest.raises(AssertionError):
        resources(configuration, receipt(usage))


def test_native_decision_usage_does_not_require_cache_fields():
    configuration = {'provider': 'openrouter', 'usd_per_million': {'input': .042, 'output': 0}}
    result = resources(configuration, receipt({'input_tokens': 1000, 'output_tokens': 50}))
    assert result['usage_estimate_usd'] == pytest.approx(.000042)
    assert result['reasoning_or_thinking_tokens'] is None


@pytest.mark.parametrize('charge', [0, .0123])
def test_reported_charge_takes_precedence_even_when_zero(charge):
    usage = {'input_tokens': 1000, 'output_tokens': 50, 'cost': charge}
    result = resources(model('openrouter'), receipt(usage))
    assert result['usage_estimate_usd'] == pytest.approx(.0026)
    assert result['selected_cost_usd'] == charge
    assert result['selected_cost_basis'] == 'server_reported'


def test_missing_cache_breakdown_does_not_invent_a_price_estimate():
    result = resources(model(), receipt({'input_tokens': 1000, 'output_tokens': 50, 'cost': .01}))
    assert result['usage_estimate_usd'] is None
    assert result['selected_cost_usd'] == .01


def test_reasoning_cannot_exceed_output_tokens():
    with pytest.raises(AssertionError):
        resources(model(), receipt({'input_tokens': 100, 'output_tokens': 10,
                                    'output_tokens_details': {'reasoning_tokens': 11}}))


def test_nearest_rank_p95_and_median_exclude_missing_intervals():
    result = latency([None, *range(1, 21)])
    assert result['median'] == 10.5
    assert result['p95_nearest_rank'] == 19
    assert result['known_records'] == 20 and result['missing_records'] == 1
    assert latency([None])['median'] is None
    assert latency([])['p95_nearest_rank'] is None


def test_successful_response_denominators_exclude_failures():
    rows = [
        {'status': 'complete', 'selected_cost_usd': .2, 'latency_seconds': 2, 'reasoning_or_thinking_tokens': 0},
        {'status': 'complete', 'selected_cost_usd': .4, 'latency_seconds': 4, 'reasoning_or_thinking_tokens': 10},
        {'status': 'failed', 'selected_cost_usd': 99, 'latency_seconds': .01, 'reasoning_or_thinking_tokens': 1000},
    ]
    result = successful_metrics(rows)
    assert result['successful_requests'] == result['known_cost_responses'] == result['reasoning_reported_responses'] == 2
    assert result['known_mean_cost_usd'] == pytest.approx(.3)
    assert result['median_latency_seconds'] == 3 and result['p95_latency_seconds'] == 4
    assert result['median_reasoning_tokens'] == 5


def test_missing_successful_usage_does_not_become_zero():
    rows = [
        {'status': 'complete', 'selected_cost_usd': .2, 'latency_seconds': 2, 'reasoning_or_thinking_tokens': 0},
        {'status': 'complete', 'selected_cost_usd': None, 'latency_seconds': 4, 'reasoning_or_thinking_tokens': None},
    ]
    result = successful_metrics(rows)
    assert result['successful_requests'] == 2
    assert result['known_cost_responses'] == result['reasoning_reported_responses'] == 1
    assert result['known_mean_cost_usd'] == .2 and result['median_reasoning_tokens'] == 0


def test_summary_comparison_rejects_changed_measures_and_missing_values():
    compare({'cost': .1 + .2}, {'cost': .3}, 'model')
    with pytest.raises(AssertionError, match='model.cost'):
        compare({'cost': .3}, {'cost': .4}, 'model')
    with pytest.raises(AssertionError, match='model.cost'):
        compare({'cost': None}, {'cost': 0}, 'model')
