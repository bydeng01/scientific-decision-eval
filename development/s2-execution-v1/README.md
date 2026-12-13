# Jev 1.13, GPT-5.6 Luna, Terra and Sol, GPT-6 Astra and Claude Sonnet 5

Each of the ten cases has two Choices. With five repetitions per case,
the evaluation schedules 50 requests and scores 100 answers per model.

Each model received the same evidence and candidate relations. Jev used its
native Choice interface. The other models returned candidate IDs using a JSON schema.
The same code computed scientific outputs and claim labels for all models.
The [case index](COVERAGE.md) shows which Choices use models or rules.
See [Model sources](MODEL_SOURCES.md) for interfaces and prices.

## Offline checks

Run these commands from the repository root with Python 3.12.

```sh
python3 -B development/s2-execution-v1/run.py check
python3 -B development/s2-execution-v1/run.py dry-run --output results/s2-dry-run-new
python3 -B development/s2-execution-v1/run.py verify --output results/s2-dry-run-new
python3 -B development/s2-execution-v1/run.py score --output results/s2-dry-run-new
```

`check` validates the cases and tests the runner. `dry-run` assembles the
requests and simulates responses. Both run offline. To check the published
results, use the [reproduction commands](../../REPRODUCING.md).

## New experiments

Set `OPENROUTER_API_KEY`, `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` in the
environment or use `scripts/configure_science_keys.py`. The script stores
credentials in `.env.local`, which Git ignores.

`prepare` runs offline. **`run --live` sends paid requests without a spending
cap.** Add `--limit N` to limit the number of new requests per invocation.

```sh
python3 -B scripts/configure_science_keys.py --check
python3 -B development/s2-execution-v1/run.py prepare --output results/s2-run-new
python3 -B development/s2-execution-v1/run.py run --output results/s2-run-new --live
python3 -B development/s2-execution-v1/run.py score --output results/s2-run-new
```

Use a new output directory for each experiment. It stores the inputs,
configuration and code. Repeating `run` starts only pending jobs. The runner
records failures and uncertain outcomes without retrying or switching
providers. Use `verify` and `score` on newly prepared directories and
`scripts/verify_release.py` on the published runs.

## Settings and scoring

[config.json](config.json) lists the requested model IDs, accepted response IDs,
prices and request settings. The runner sends one request at a time with a
300-second timeout. It shuffles the cases and rotates the model order.
GPT models use medium reasoning effort. Sonnet uses adaptive thinking with
medium effort. Both have a 32,768-token output limit. Jev requests omit
reasoning and output limits.

Models see evidence, records, questions and candidates. Requests exclude
reference answers, rationales, constructed claims and expected outputs.
Code handles counting, filtering, arithmetic and claim labels. Rules resolve
20 scientific Choices and the missing-option test. The reference oracle
checks downstream calculations for all 40 scientific Choices.

Reports score Choices, downstream outputs and claim labels separately.
Failed requests count toward the denominator for each accuracy metric. Unknown
scientific quantities remain null. Repetitions measure variation on the
same ten cases.

`attempts/` stores each request, raw response and parsed prediction. Reports
record service IDs, failures, timing and available usage data.
`scripts/verify_paper_resources.py` computes cost, cache usage and reasoning
tokens from the raw responses.
