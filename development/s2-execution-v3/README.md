# Third model cohort

This cohort evaluates GLM-5.3-Flash and Kimi K3 on the same ten cases and twenty
Choices as [the first cohort](../s2-execution-v1/README.md). Each model has fifty
planned requests across five repetitions.

| Local ID | Requested model | Fixed OpenRouter service | Reasoning |
| --- | --- | --- | --- |
| `glm_flash` | `z-ai/glm-5.3-flash` | Fireworks | high |
| `kimi_k3` | `moonshotai/kimi-k3` | Moonshot AI (`moonshotai/mxfp4`) | high |

[config.json](config.json) records exact routes, accepted response IDs and prices.
The recorded catalog identifies GLM version 20260826 and Kimi version 20260715;
Kimi's route lists mxfp4 quantization, and GLM's does not specify quantization.
Both request `high`, the middle documented effort setting, and a 32,768-token
output limit. See [MODEL_SOURCES.md](MODEL_SOURCES.md) and
[provider_catalog.json](provider_catalog.json) for the interface sources.

Run from the repository root with Python 3.12:

```sh
python3 -B development/s2-execution-v3/run.py check
python3 -B development/s2-execution-v3/run.py dry-run --output results/s2-glm-kimi-dry-new
python3 -B development/s2-execution-v3/run.py prepare --output results/s2-glm-kimi-new
python3 -B development/s2-execution-v3/run.py run --output results/s2-glm-kimi-new --live
python3 -B development/s2-execution-v3/run.py verify --output results/s2-glm-kimi-new
python3 -B development/s2-execution-v3/run.py score --output results/s2-glm-kimi-new
```

Supply an OpenRouter key through the environment or `scripts/configure_science_keys.py`.
Preparation and simulation are offline; `run --live` makes paid requests. The
first cohort's [execution and resume rules](../s2-execution-v1/README.md#new-experiments)
apply, including `--limit N`, serial requests, a 300-second deadline and no
retries or fallbacks.

The recorded run is in `results/s2-execution-glm-kimi-live-v1`. GLM was excluded
from the paper comparison because 41 of its fifty requests were rate-limited;
its responses and failures remain available. Use the root
[reproduction guide](../../REPRODUCING.md) for saved results and a new output
directory for another experiment.
