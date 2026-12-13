# Second model cohort

This cohort adds five configurations using the same cases, candidates and scoring
as [the first cohort](../s2-execution-v1/README.md). Each configuration has fifty
planned requests across five repetitions.

| Local ID | Requested model | Service | Reasoning |
| --- | --- | --- | --- |
| `qwen_flash` | `qwen/qwen3.8-flash` | Alibaba through OpenRouter | medium |
| `qwen_max` | `qwen/qwen3.8-max-0902` | Alibaba through OpenRouter | medium |
| `deepseek_flash` | `deepseek/deepseek-v4.1-flash` | Fireworks through OpenRouter | high |
| `deepseek_pro` | `deepseek/deepseek-v4-pro-0813` | Fireworks through OpenRouter | high |
| `opus5` | `claude-opus-5` | Anthropic | adaptive, medium |

Exact routes, accepted response IDs and prices are in [config.json](config.json).
[MODEL_SOURCES.md](MODEL_SOURCES.md) and [provider_catalog.json](provider_catalog.json)
document the settings available when the experiments ran. DeepSeek requests
`high` explicitly; interface settings do not equate internal computation across
models.

Run from the repository root with Python 3.12:

```sh
python3 -B development/s2-execution-v2/run.py check
python3 -B development/s2-execution-v2/run.py dry-run --output results/s2-extension-dry-new
python3 -B development/s2-execution-v2/run.py prepare --output results/s2-extension-new
python3 -B development/s2-execution-v2/run.py run --output results/s2-extension-new --live
python3 -B development/s2-execution-v2/run.py verify --output results/s2-extension-new
python3 -B development/s2-execution-v2/run.py score --output results/s2-extension-new
```

Supply OpenRouter and Anthropic credentials through environment variables or
`scripts/configure_science_keys.py`. Preparation and simulation are offline;
`run --live` makes paid requests. The first cohort's
[execution and resume rules](../s2-execution-v1/README.md#new-experiments) apply,
including `--limit N`, serial requests, a 300-second deadline and no retries or
fallbacks. Each model has a 32,768-token output limit.

The recorded run is in `results/s2-execution-extension-live-v1`. Use the root
[reproduction guide](../../REPRODUCING.md) for those saved results, and a new
output directory for another experiment. `regression_config.json` supplies the
original six-model configuration for the shared regression tests.
