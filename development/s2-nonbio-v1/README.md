# Treatment units and replication claims

These six case groups ask what counts as a treatment application, experimental
unit or repeated measurement. They contain eleven scientific claims and one
engineering check, drawn from five sources. D01 and D03 share a source.

[CASES.md](CASES.md) gives the evidence, claims, fifteen Choice definitions,
reference answers and limits of each source.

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

From the repository root:

```sh
python3 -B development/s2-nonbio-v1/verify_cases.py
python3 -B development/s2-nonbio-v1/test_preflight.py
```

The parser was written for these prepared English passages. It matches complete
clauses, extracts identifiers and quantities, and applies the case's scope before
counting. Unrecognized or conflicting text remains unresolved. The tests exercise
scope changes, missing evidence, candidate omission and the reference derivations.
The full experiment uses the shared [S2 execution harness](../s2-execution-v1/README.md).
