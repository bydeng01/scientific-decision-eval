# Scientific Decision Evaluation

[![arXiv](https://img.shields.io/badge/arXiv-2609.24965-b31b1b.svg)](https://arxiv.org/abs/2609.24965)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)

Code and data for [*Jev for Scientific Decisions: Evaluating Semantic Choices and
Their Consequences*](https://arxiv.org/abs/2609.24965).

Ten samples may come from ten independent cultures or from a single culture.
The distinction determines whether the independent-culture count is ten or one.
We ask whether models can make these scientific judgments accurately and
efficiently, and whether final claim labels reveal errors in the quantities
computed from those judgments.

We evaluate Jev, a model that answers questions about supplied information,
alongside eleven other model configurations. We built cases from published
studies and a shared evaluation harness covering **20 semantic Choices in
10 cases**, with five repetitions per configuration. Each Choice asks the model
to select a relation from explicit candidates. Every model receives the same
evidence and candidates. Shared code computes the scientific outputs and assesses
a claim. We score the selected relations, outputs and final labels separately.

## Main findings

- **Jev answered every Choice correctly in all five repetitions.** It also
  produced exact downstream outputs, matching five other configurations on both
  measures. Among successful responses in these runs, Jev had the lowest observed
  median latency (0.335 seconds) and known mean cost (about $0.000060 per response).
- **A correct final label can hide a wrong scientific result.** Three comparison
  models made seven wrong selections on the culture question. Each changed the
  independent-culture counts while preserving the correct claim label. Checking
  the relations and quantities exposed errors that label accuracy missed.

The comparison uses prepared English evidence and fixed candidates. Repetitions
measure consistency on the same ten development cases. All ten reference labels
are `inconsistent`, so we compare models primarily on semantic and downstream
correctness.

[See all twelve models and the seven errors](results/s2-thirteen-model-analysis-v1/REPORT.md).

## Reproduce the results

Run both commands from the repository root with Python 3.12. They use only the
standard library.

```sh
python3 -B scripts/verify_paper_metrics.py
python3 -B scripts/verify_paper_resources.py
```

The scripts recompute correctness, latency, cost and reported reasoning tokens
from the saved responses. Both run offline. See the [reproduction guide](REPRODUCING.md)
for tests, source availability and new model runs.

## Data and experiments

The collection contains 40 scientific Choices across 20 case groups. The paper
compares models on 20 Choices in ten cases. Deterministic rules resolve the
other 20 Choices. A separate test checks how the code handles a missing answer
option. Model requests exclude reference answers and rationales.

| Material | Where to find it |
| --- | --- |
| Evidence, questions and answers | [Treatment units and replication](development/s2-nonbio-v1/CASES.md), [non-biological cases](development/s2-nonbio-expansion/batch-001/CASES.md), [biological cases](development/s2-biology-expansion/batch-001/CASES.md) |
| Which cases use models or rules | [Case coverage](development/s2-execution-v1/COVERAGE.md) |
| Shared execution code and tests | [Python package](development/s2_execution/) |
| Model settings and commands | [Cohort 1](development/s2-execution-v1/README.md), [cohort 2](development/s2-execution-v2/README.md), [cohort 3](development/s2-execution-v3/README.md) |

## License

Original code and project-authored documentation are licensed under the
[Apache License 2.0](LICENSE). Third-party papers, figures and source materials
retain their own copyright and licensing terms. The case records include attribution.
