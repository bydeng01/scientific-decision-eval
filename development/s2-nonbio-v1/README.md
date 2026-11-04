# Treatment units and replication claims

These six case groups ask what counts as a treatment application, experimental
unit or repeated measurement. They contain eleven scientific claims and one
engineering check, drawn from five sources. D01 and D03 share a source.

[CHOICES_REVIEW.md](CHOICES_REVIEW.md) gives the evidence, claims, fifteen Choice
definitions and reference answers. [ALL_CASES_REVIEW.md](ALL_CASES_REVIEW.md)
records source locations and review scope; the author's question-level decisions
are in [REVIEW_LOG.md](choice-review-v1/REVIEW_LOG.md).

## Files

| File | Contents |
| --- | --- |
| [inputs/evidence.json](inputs/evidence.json) | Evidence passages and source locations |
| [inputs/cases.json](inputs/cases.json) | Claims, targets and scope filters |
| [inputs/sources.json](inputs/sources.json) | Source records and versions |
| [choice-review-v1/inputs.json](choice-review-v1/inputs.json) | Choice questions and candidates |
| [choice-review-v1/evaluation.json](choice-review-v1/evaluation.json) | Reference choices and review attribution |
| [evaluation/references.json](evaluation/references.json) | Reference relations, counts, labels and actions |
| [rules.py](rules.py) | Evidence parsing and deterministic calculations |

## Run the checks

From the repository root:

```sh
python3 -B development/s2-nonbio-v1/choice-review-v1/verify_review.py
python3 -B development/s2-nonbio-v1/check_counts.py
python3 -B development/s2-nonbio-v1/test_preflight.py
```

The parser was written for these prepared English passages. It matches complete
clauses, extracts identifiers and quantities, and applies the case's scope before
counting. Unrecognized or conflicting text remains unresolved. The tests exercise
scope changes, missing evidence, candidate omission and the reference derivations.
The full experiment uses the shared [S2 execution harness](../s2-execution-v1/README.md).

D03 keeps treatment level, run boundary and specimen assignment separate: the
supplied material establishes water-bath temperature control but leaves the
run count unknown. The original source review also records a 295/285 W discrepancy
for H01; its column-ID questions do not depend on either value. See
[the review scope](ALL_CASES_REVIEW.md#4-inherited-human-review-and-translation-check)
for these qualifications.
