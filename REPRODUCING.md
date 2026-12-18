# Reproducing the paper

Run these commands from the repository root with Python 3.12. The metric checks
use the standard library and make no API requests.

```sh
python3 -B scripts/verify_paper_metrics.py
python3 -B scripts/verify_paper_resources.py
```

The first script independently recomputes correctness for the paper's twelve
configurations from saved responses. Downstream exactness compares every declared
scientific output by value and type, excluding clause judgments and labels. Joint
correctness also requires both Choices to match their references.

The second script recomputes latency, known cost and reported reasoning tokens.
Resource comparisons use successful responses and the prices recorded for these
runs. Both scripts leave the saved results unchanged.

To validate the case definitions, reference calculations and all thirteen saved
model configurations, including GLM, run the full offline check.

```sh
python3 -B scripts/verify_release.py
```

The [results table](results/s2-thirteen-model-analysis-v1/REPORT.md) covers
the twelve paper configurations. GLM-5.3-Flash received 41 rate-limit errors
in 50 requests. Its records remain available for the full check.

## Source availability

A single author reviewed the reference answers and their rationales. The
[case index](development/s2-execution-v1/COVERAGE.md) marks the cases that
also received a source check.

All inputs needed to reproduce the scores are included. The source records
give links and version details for the four PDFs omitted from this repository.

- [Non-biological sources](development/s2-nonbio-expansion/batch-001/sources.json)
  cover `paired-fixed-1806.01871v1.pdf`, `metrology-1510.07866v3.pdf` and
  `cloud-2014-report.pdf`.
- [Biological sources](development/s2-biology-expansion/batch-001/sources.json)
  cover `luria-delbruck-1943.pdf`.

The case checks require the distributed evidence files. The four PDFs are
optional. To consult them, use the versions listed in the source records.

## Tests

Run the metric, counting and execution tests from the repository root.

```sh
python3 -m pip install -r requirements.txt
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -B -m pytest -p no:cacheprovider -q
```

Each command below checks the case records and runs the tests for one set of
models using only the Python standard library. The tests use simulated
responses and block network access.

```sh
python3 -B development/s2-execution-v1/run.py check
python3 -B development/s2-execution-v2/run.py check
python3 -B development/s2-execution-v3/run.py check
```

## New model runs

All models use the same [evaluation code](development/s2_execution/).
Each configuration specifies the model versions, endpoints and request settings.

| Models | Settings | Commands |
| --- | --- | --- |
| Jev 1.13, GPT-5.6 Luna, Terra and Sol, GPT-6 Astra, Claude Sonnet 5 | [Configuration](development/s2-execution-v1/config.json) | [Run instructions](development/s2-execution-v1/README.md) |
| Qwen3.8 Flash and Max 0902, DeepSeek V4.1 Flash and V4 Pro 0813, Claude Opus 5 | [Configuration](development/s2-execution-v2/config.json) | [Run instructions](development/s2-execution-v2/README.md) |
| GLM-5.3-Flash, Kimi K3 | [Configuration](development/s2-execution-v3/config.json) | [Run instructions](development/s2-execution-v3/README.md) |

Use a new output directory for each experiment. Preparation runs offline.
`run --live` makes paid API requests.
