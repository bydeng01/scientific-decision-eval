# Biological cases

[CASES.md](CASES.md) presents the four cases, their eight Choices and the
expected scientific outputs. [sources.json](sources.json) lists the original
studies, source locations and limitations.

The models receive evidence and candidates from [inputs.json](inputs.json).
[derive.py](derive.py) computes the outputs from the selected relations.
[evaluation.json](evaluation.json) contains the reference answers and counts.
An unknown count is recorded as `null`.

Run the case checks from the repository root.

```sh
python3 -B development/s2-biology-expansion/batch-001/verify_batch.py
```
