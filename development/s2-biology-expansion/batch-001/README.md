# Biological cases

This package contains 4 biological cases and 8 Choices. The author reviewed all 4 cases and 8 reference answers.

| Group | Scientific distinction | Questions | Status |
| --- | --- | --- | --- |
| [B001](BATCH_REVIEW.md#b001) | Developmental exposure of future-generation germ cells | 2 | author_reviewed |
| [B002](BATCH_REVIEW.md#b002) | Clonal amplification separates mutation origins from colony counts | 2 | author_reviewed |
| [B003](BATCH_REVIEW.md#b003) | Pre-assay pooling merges outcomes and reuses the same contributors | 2 | author_reviewed |
| [B004](BATCH_REVIEW.md#b004) | Somatic mosaicism and a non-specific germline phenotype marker | 2 | author_reviewed |

[BATCH_REVIEW.md](BATCH_REVIEW.md) presents the evidence, questions, references and inference boundaries. `inputs.json` contains the evidence and candidates; `evaluation.json` keeps the references separate. `derive.py` computes the scientific outputs from the selected relations.

[SOURCE_REVIEW.md](SOURCE_REVIEW.md) records the inspected source locations and limits. [REVIEW_LOG.md](REVIEW_LOG.md) records the author's decisions and dates.

Run the case checks from the repository root:

```sh
python3 -B development/s2-biology-expansion/batch-001/verify_batch.py
```

After editing the JSON records, regenerate the case documentation with `render_review.py`.
