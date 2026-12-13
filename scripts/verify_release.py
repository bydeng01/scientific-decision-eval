"""Validate scientific cases and reproduce saved S2 scores without network access."""
import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import socket
import subprocess
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from development.s2_execution import providers, run, scoring
from development.s2_execution.run import Runner

COHORTS = {
    'original': ('v1', 's2-execution-live-v1'),
    'extension': ('v2', 's2-execution-extension-live-v1'),
    'glm_kimi': ('v3', 's2-execution-glm-kimi-live-v1'),
}


def read(path):
    return json.loads(path.read_text())


def blocked(*args, **kwargs):
    raise RuntimeError('Release verification is offline')


@contextmanager
def offline():
    with (
        patch.object(socket, 'socket', blocked),
        patch.object(socket, 'create_connection', blocked),
        patch.object(run, 'http_transport', blocked),
        patch.object(providers, 'http_transport', blocked),
    ):
        yield


@offline()
def verify_cohort(name):
    version, directory = COHORTS[name]
    runner = Runner(version)
    path = ROOT / 'results' / directory
    groups, config, plan = (read(path / f'{n}.json') for n in ('inputs', 'config', 'plan'))
    assert groups == run.load_inputs(), 'Published inputs differ from executed inputs'
    assert plan == run.matrix(groups, config), 'Request assembly changed'
    refs = read(path / 'evaluation_only/references.json')
    assert refs == scoring.load_references(groups), 'Reference answers or outcomes changed'
    expected_oracle = read(path / 'evaluation_only/oracle.json')
    assert scoring.oracle(groups, refs) == {k: v for k, v in expected_oracle.items() if k != 'wall_seconds'}
    code = read(path / 'code_predictions.json')
    for saved, actual in zip(code, run.run_code(groups), strict=True):
        stable = lambda row: {k: v for k, v in row.items() if k not in {'wall_seconds', 'cpu_seconds'}}
        assert stable(saved) == stable(actual), 'Deterministic output changed'
    records = runner.validate_attempts(path)
    assert len(records) == len(plan['jobs'])
    report = read(sorted((path / 'reports').glob('*.json'))[-1])
    for model in config['models']:
        lane = {(rep, row['group_id']): row for rep in range(config['repetitions']) for row in code}
        lane.update({(r['repeat'], r['group_id']): r for r in records if r['model_id'] == model['id']})
        actual = scoring.score_lane(groups, refs, lane, config['repetitions'])
        saved = report['model_scores'][model['id']]
        assert actual == {k: v for k, v in saved.items() if k != 'execution_completion'}, model['id']
        assert saved['execution_completion']['recorded_requests'] == sum(r['model_id'] == model['id'] for r in records)
    return {'cohort': name, 'requests_reparsed': len(records), 'models_rescored': len(config['models']),
            'request_assembly_identical': True, 'references_identical': True,
            'deterministic_outputs_identical': True, 'saved_scores_identical': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cohort', choices=COHORTS, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.cohort:
        print(json.dumps(verify_cohort(args.cohort)))
        return
    validators = [
        'development/s2-nonbio-v1/choice-review-v1/verify_review.py',
        'development/s2-nonbio-expansion/batch-001/verify_batch.py',
        'development/s2-biology-expansion/batch-001/verify_batch.py',
    ]
    for name in validators:
        subprocess.run([sys.executable, '-B', str(ROOT / name), '--release'],
                       cwd=ROOT, check=True, capture_output=True, text=True)
    cohorts = [verify_cohort(name) for name in COHORTS]
    print(json.dumps({'status': 'passed',
                      'content_packages_verified': len(validators), 'cohorts': cohorts}, indent=2))


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as exc:
        raise SystemExit((exc.stdout or '') + (exc.stderr or ''))
