# Running the model comparison

The first cohort compares Jev, GPT-5.6 Luna, Terra and Sol, GPT-6 Astra, and
Claude Sonnet 5. Each configuration answers twenty Choices in ten cases, repeated
five times: fifty requests and one hundred semantic answers per configuration.

The harness gives every model the same prepared evidence and candidate relations.
Jev uses its native Choice interface; the other models return candidate IDs in a
JSON schema. Shared code computes the scientific outputs and claim labels.
[Coverage](COVERAGE.md) lists the model and code routes, and
[model sources](MODEL_SOURCES.md) documents the interfaces and recorded prices.

## Offline checks

Run from the repository root with Python 3.12:

```sh
python3 -B development/s2-execution-v1/run.py check
python3 -B development/s2-execution-v1/run.py dry-run --output results/s2-dry-run-new
python3 -B development/s2-execution-v1/run.py verify --output results/s2-dry-run-new
python3 -B development/s2-execution-v1/run.py score --output results/s2-dry-run-new
```

`check` validates the cases and tests the runner. `dry-run` assembles requests and
uses simulated responses. Neither command calls a model. Use the repository's
[reproduction commands](../../REPRODUCING.md) to check the published results.

## New experiments

Set `OPENROUTER_API_KEY`, `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` in your
environment, or use `scripts/configure_science_keys.py`. Then prepare a new run:

```sh
python3 -B scripts/configure_science_keys.py --check
python3 -B development/s2-execution-v1/run.py prepare --output results/s2-run-new
python3 -B development/s2-execution-v1/run.py run --output results/s2-run-new --live
python3 -B development/s2-execution-v1/run.py score --output results/s2-run-new
```

`prepare` is offline; `run --live` makes paid requests with no monetary cap.
`--limit N` limits the number of new requests in that invocation. Repeating `run`
continues unstarted jobs. Completed failures and requests with uncertain outcomes
are retained, with no automatic retry or provider fallback. Credentials stay in
the environment or the ignored `.env.local` file.

Each experiment requires a new output directory. Prepared runs keep their inputs,
configuration and code together so a resumed run uses the same experiment.
The `verify` and `score` subcommands apply to those newly prepared directories;
the published runs are checked with `scripts/verify_release.py`.

## Settings and scoring

[config.json](config.json) records exact model IDs, accepted response IDs, prices
and request settings. Requests are serial, with a shuffled case order, rotating
model order and a 300-second deadline. OpenAI models request medium reasoning;
Sonnet uses adaptive thinking with medium effort. Their output limit is 32,768
tokens. Jev leaves reasoning and output-limit parameters unspecified.

Inputs contain evidence, records, questions and candidates. Reference answers,
review notes, constructed claims and expected outputs are withheld. Counting,
filtering, arithmetic and label composition run in code. A code-only condition
resolves twenty scientific Choices and the engineering control; a reference
oracle checks the downstream calculations for all forty scientific Choices.

Correctness uses all planned answers or requests, including failed requests in
the denominator. Reports separate semantic correctness, downstream outputs and
claim labels. Unknown scientific quantities remain null. Five repetitions describe
variation on the same inputs; the scientific sample remains ten model-resolved
cases.

For each request, `attempts/` stores the sent request, raw response and parsed
prediction. Reports retain service identities, failures, timing and available
usage. Paper resource metrics are recomputed from raw responses by
`scripts/verify_paper_resources.py`, including cache and reasoning fields omitted
by the first cohort's original usage normalizer.
