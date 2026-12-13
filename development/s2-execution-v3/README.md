# GLM-5.3-Flash and Kimi K3

The evaluation used the same [ten cases](../s2-execution-v1/COVERAGE.md)
and 20 Choices as Jev. Five repetitions gave 50 planned requests per model.
Rate limits blocked 41 GLM requests, so the paper excludes GLM from the comparison.
The saved run includes its responses and failures.

| Local ID | Requested model | Fixed OpenRouter service | Reasoning |
| --- | --- | --- | --- |
| `glm_flash` | `z-ai/glm-5.3-flash` | Fireworks | high |
| `kimi_k3` | `moonshotai/kimi-k3` | Moonshot AI (`moonshotai/mxfp4`) | high |

[config.json](config.json) lists the routes, accepted response IDs and prices.
[MODEL_SOURCES.md](MODEL_SOURCES.md) documents the interfaces.
The [endpoint catalog](provider_catalog.json) lists GLM version 20260826 and
Kimi version 20260715. Kimi's endpoint specifies mxfp4 quantization. GLM's
endpoint leaves quantization unspecified. Both models used `high`, the
middle effort setting, with a 32,768-token output limit.

Run these commands from the repository root with Python 3.12. Set the
OpenRouter key in the environment or use `scripts/configure_science_keys.py`.
Preparation and simulation run offline. **`run --live` sends paid requests.**

```sh
python3 -B development/s2-execution-v3/run.py check
python3 -B development/s2-execution-v3/run.py dry-run --output results/s2-glm-kimi-dry-new
python3 -B development/s2-execution-v3/run.py prepare --output results/s2-glm-kimi-new
python3 -B development/s2-execution-v3/run.py run --output results/s2-glm-kimi-new --live
python3 -B development/s2-execution-v3/run.py verify --output results/s2-glm-kimi-new
python3 -B development/s2-execution-v3/run.py score --output results/s2-glm-kimi-new
```

The runner sends one request at a time with a 300-second timeout and no
retries or provider fallbacks. See [New experiments](../s2-execution-v1/README.md#new-experiments)
for `--limit N` and instructions on resuming a run.

Use a new output directory for each experiment. To check the saved results in
`results/s2-execution-glm-kimi-live-v1`, see the
[reproduction guide](../../REPRODUCING.md).
