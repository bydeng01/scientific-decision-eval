# Qwen3.8, DeepSeek V4.1 Flash, DeepSeek V4 Pro 0813 and Claude Opus 5

These five models used the same ten cases, candidates and
[scoring rules](../s2-execution-v1/README.md#settings-and-scoring) as Jev.
Each request covered two Choices. Five repetitions gave 50 planned requests
per model.

| Local ID | Requested model | Service | Reasoning |
| --- | --- | --- | --- |
| `qwen_flash` | `qwen/qwen3.8-flash` | Alibaba through OpenRouter | medium |
| `qwen_max` | `qwen/qwen3.8-max-0902` | Alibaba through OpenRouter | medium |
| `deepseek_flash` | `deepseek/deepseek-v4.1-flash` | Fireworks through OpenRouter | high |
| `deepseek_pro` | `deepseek/deepseek-v4-pro-0813` | Fireworks through OpenRouter | high |
| `opus5` | `claude-opus-5` | Anthropic | adaptive, medium |

[config.json](config.json) lists the routes, accepted response IDs and prices.
[MODEL_SOURCES.md](MODEL_SOURCES.md) and [provider_catalog.json](provider_catalog.json)
document the available settings. Each model had a 32,768-token output limit.
Reasoning effort settings can correspond to different amounts of computation
across models.

Run these commands from the repository root with Python 3.12. Set OpenRouter
and Anthropic credentials in the environment or use
`scripts/configure_science_keys.py`. Preparation and simulation run offline.
**`run --live` sends paid requests.**

```sh
python3 -B development/s2-execution-v2/run.py check
python3 -B development/s2-execution-v2/run.py dry-run --output results/s2-extension-dry-new
python3 -B development/s2-execution-v2/run.py prepare --output results/s2-extension-new
python3 -B development/s2-execution-v2/run.py run --output results/s2-extension-new --live
python3 -B development/s2-execution-v2/run.py verify --output results/s2-extension-new
python3 -B development/s2-execution-v2/run.py score --output results/s2-extension-new
```

The runner sends one request at a time with a 300-second timeout and no
retries or provider fallbacks. See [New experiments](../s2-execution-v1/README.md#new-experiments)
for `--limit N` and instructions on resuming a run.

Use a new output directory for each experiment. To check the saved results in
`results/s2-execution-extension-live-v1`, see the
[reproduction guide](../../REPRODUCING.md).
