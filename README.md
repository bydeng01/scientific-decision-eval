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
evidence and candidates; shared code computes the scientific outputs and assesses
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

## Reproduce the results

Using Python 3.12, run from the repository root. These checks use the standard
library:

```sh
python3 -B scripts/verify_paper_metrics.py
python3 -B scripts/verify_paper_resources.py
```

The scripts recompute correctness, latency, cost and reported reasoning tokens
from the saved responses. They run offline and leave the results unchanged. See the
[reproduction guide](REPRODUCING.md) for tests and new model runs,
and [source availability](RELEASE.md) for the included evidence materials.

## Data and experiments

The full collection contains 40 scientific Choices in 20 case groups. The ten
cases in the paper comparison account for 20 Choices; deterministic parsers
resolve the remaining 20. A separate code test checks the handling of a missing
answer option. Reference answers and review notes are stored separately and
excluded from model requests.

| Material | Where to find it |
| --- | --- |
| Cases, evidence and reference interpretations | [Original cases](development/s2-nonbio-v1/CHOICES_REVIEW.md), [non-biological expansion](development/s2-nonbio-expansion/batch-001/BATCH_REVIEW.md), [biological expansion](development/s2-biology-expansion/batch-001/BATCH_REVIEW.md) |
| Model and code routing, source-review coverage | [Coverage table](development/s2-execution-v1/COVERAGE.md) |
| Saved results and request failures | [Model comparison](results/s2-thirteen-model-analysis-v1/REPORT.md), [error analysis](results/s2-thirteen-model-analysis-v1/ERRORS.md) |
| Shared execution code and tests | [Python package](development/s2_execution/) |
| Instructions for new model runs | [Execution v1](development/s2-execution-v1/README.md), [v2](development/s2-execution-v2/README.md), [v3](development/s2-execution-v3/README.md) |

The saved results also include GLM-5.3-Flash, excluded from the paper comparison after
rate limits prevented 41 of its 50 requests from completing.

## License

Original code and project-authored documentation are licensed under the
[Apache License 2.0](LICENSE). Third-party papers, figures and source materials
retain their own copyright and licensing terms; attribution appears in the case
records.
