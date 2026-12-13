# References and scoring

[CASES.md](../CASES.md) describes the eleven claims and their sources.
For each claim, the scorer compares the relation extracted from the
[evidence](../inputs/evidence.json), the count, the label and the recommended
action with the [reference answers](references.json). A separate check uses
the reviewed relation directly to test the calculations independently of
text extraction.

| Reference label | Claims | Meaning |
| --- | --- | --- |
| `supported` | 5 | All quantities in the claim agree with the relation. |
| `inconsistent` | 5 | At least one quantity disagrees with the relation. |
| `insufficient` | 1 | The evidence leaves a required count unknown. |

In [D03](../CASES.md#d03), the evidence identifies where the water temperature
is controlled (`treatment_level`). It leaves `run_boundary` and
`specimen_assignment` as `not_stated`, so the count is `null`. The scorer
checks all three fields and the request for records linking specimens to runs.

Unsupported input or a parsing failure triggers review and counts as an error.
The confusion matrix records the resulting `null` label separately from
`insufficient`. The scorer also counts missed inconsistencies and false alarms.

[D01-O](../CASES.md#d01) falls outside the eleven claims. The test checks
the ordinary rule output and the action triggered by `other` when the correct
option is absent. These scores cover the rules on the supplied passages.
They exclude model performance and any decisions made after requesting records.
