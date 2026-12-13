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
model configurations, including GLM, run:

```sh
python3 -B scripts/verify_release.py
```

[Source availability](RELEASE.md) describes the included evidence materials and
the source PDFs needed only for inspecting the original studies.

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
Each `run.py` selects its own configuration and response format. The first cohort
retains the original token fields so its saved responses can be checked against
the original predictions.

Follow [execution v1](development/s2-execution-v1/README.md),
[v2](development/s2-execution-v2/README.md) or
[v3](development/s2-execution-v3/README.md) for the corresponding model cohort.
Their configurations record the endpoints, model versions and request settings
used in the paper. Preparation is offline; live execution makes paid API requests.
Use a new output directory for each experiment.
