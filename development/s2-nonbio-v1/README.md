# Treatment units and replication claims

These six case groups ask what counts as a treatment application, experimental
unit or repeated measurement. They cover eleven scientific claims from five
sources. D01 and D03 share a source.

[CASES.md](CASES.md) gives the evidence and reference answers for 14 scientific
Choices. A separate test (D01-O) removes the correct option from D01 to check
how the code handles an incomplete set of candidates.

## Files

| File | Contents |
| --- | --- |
| [inputs/evidence.json](inputs/evidence.json) | Evidence passages and source locations |
| [inputs/cases.json](inputs/cases.json) | Claims, targets and scope filters |
| [inputs/sources.json](inputs/sources.json) | Citations, source URLs and limitations |
| [choices/inputs.json](choices/inputs.json) | Choice questions and candidates |
| [choices/evaluation.json](choices/evaluation.json) | Reference choices and review attribution |
| [evaluation/references.json](evaluation/references.json) | Reference relations, counts, labels and actions |
| [rules.py](rules.py) | Evidence parsing and deterministic calculations |

## Run the checks

Run both commands from the repository root.

```sh
python3 -B development/s2-nonbio-v1/verify_cases.py
python3 -B development/s2-nonbio-v1/test_preflight.py
```

The parser matches each complete clause against patterns for the target
treatment. It extracts identifiers and quantities, then applies the scope
filters for each case before counting. Unrecognized or conflicting text
remains unresolved. The [scoring guide](evaluation/README.md) explains how
these outcomes affect the scores.

The [case index](../s2-execution-v1/COVERAGE.md) lists all 20 groups and the
method used for each.
