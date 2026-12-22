<div align="center">

# Jev for Scientific Decisions

*Evaluating Semantic Choices and Their Consequences*

[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![arXiv](https://img.shields.io/badge/arXiv-2609.24965-b31b1b.svg)](https://arxiv.org/abs/2609.24965)

[Paper](https://arxiv.org/abs/2609.24965) · [Results](results/s2-thirteen-model-analysis-v1/REPORT.md) · [Reproduce](#reproduce) · [Case index](development/s2-execution-v1/COVERAGE.md) · [Code](development/s2_execution/)

</div>

Scientific calculations often depend on how observations are related, such as whether
ten samples came from [one culture or ten independent cultures](development/s2-biology-expansion/batch-001/CASES.md#b002).
We write each such decision as a *Choice*, a question with a fixed list of candidate
answers. [Jev](https://docs.typesafe.ai/introduction) is a model that answers Choices
without generating text. We compare it with 11 other model configurations on 20 Choices
in ten cases drawn from published studies.

<p align="center">
  <a href="assets/jev4sci.png"><img src="assets/jev4sci.png" width="100%" alt="The model selects a relation for each Choice. Shared code computes the scientific outputs and claim label. We score the selections, outputs and label separately, and check whether both the selections and outputs are correct."></a>
</p>

## Main findings

- **Jev answered every Choice correctly in all five repetitions.** It also
  produced exact downstream outputs, matching five other configurations on both
  measures. Among successful responses in these runs, Jev had the lowest observed
  median latency (0.335 seconds) and known mean cost (about $0.000060 per response).
- **A correct final label can hide a wrong scientific result.** Three comparison
  models made seven wrong selections on the culture question. Each changed the
  independent-culture counts while preserving the correct claim label.

All models received the same evidence and answer options. We ran each of the
ten development cases five times per model to measure consistency. All ten
reference labels are `inconsistent`, so we focus on the accuracy of the
selected relations and the resulting scientific outputs.

[See all twelve models and the seven errors](results/s2-thirteen-model-analysis-v1/REPORT.md).

## Reproduce

Run both checks from the repository root with Python 3.12. They work offline
and use only the standard library.

```bash
python3 -B scripts/verify_paper_metrics.py
python3 -B scripts/verify_paper_resources.py
```

The scripts recompute accuracy, latency, cost and reported reasoning token
counts from saved responses. See the [reproduction guide](REPRODUCING.md) for
tests, sources and [model settings](REPRODUCING.md#new-model-runs).

## License

The project's code and documentation use the [Apache License 2.0](LICENSE).
Third-party materials retain their own licenses and are credited in the case records.
