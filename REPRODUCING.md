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

One author reviewed the reference answers and their rationales. The
[case table](development/s2-execution-v1/COVERAGE.md) identifies the subset
with an additional source check. No independent multi-reviewer annotation was
performed.

The repository includes the prepared evidence and all inputs needed to reproduce
the scores. Four source PDFs are omitted from this repository.
The case records link to the original sources and identify the versions used.

- [Non-biological sources](development/s2-nonbio-expansion/batch-001/sources.json)
  cover `paired-fixed-1806.01871v1.pdf`, `metrology-1510.07866v3.pdf` and
  `cloud-2014-report.pdf`.
- [Biological sources](development/s2-biology-expansion/batch-001/sources.json)
  cover `luria-delbruck-1943.pdf`.

The case checks verify these files against their recorded versions if present
in the corresponding `evidence/` directory.

## Tests

Run the metric, counting and execution tests from the repository root.

```sh
python3 -m pip install -r requirements.txt
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -B -m pytest -p no:cacheprovider -q
```

Each cohort also has a standalone check that validates its source records and
runs the relevant tests with the Python standard library.

```sh
python3 -B development/s2-execution-v1/run.py check
python3 -B development/s2-execution-v2/run.py check
python3 -B development/s2-execution-v3/run.py check
```

The execution checks use simulated responses with network access blocked in tests.

## New model runs

The three cohorts share the [execution code](development/s2_execution/).
Each `run.py` selects the configuration and response format for its models.

Follow [execution v1](development/s2-execution-v1/README.md),
[v2](development/s2-execution-v2/README.md) or
[v3](development/s2-execution-v3/README.md) for the corresponding model cohort.
Their configurations record the endpoints, model versions and request settings
used in the paper. Preparation is offline. Live execution makes paid API requests.
Use a new output directory for each experiment.
