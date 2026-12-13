# Sources for GLM-5.3-Flash and Kimi K3

The [provider catalog](provider_catalog.json) records the OpenRouter endpoints,
supported parameters and prices on 2026-09-21. We retrieved the documentation
on the same date.

| Source | Request settings |
|---|---|
| [GLM-5.3-Flash overview](https://docs.z.ai/guides/vlm/glm-5.3-flash) | The model requires thinking and supports structured JSON. The overview lists the model ID and output limit. |
| [GLM Chat Completion API](https://docs.z.ai/api-reference/llm/chat-completion) | GLM-5.3-Flash supports `low`, `high` and `max` effort. We used `high`. |
| [GLM official pricing](https://docs.z.ai/guides/overview/pricing) | Z.AI publishes input, cache-read and output prices. We estimated costs using the selected OpenRouter endpoint's recorded rates. |
| [GLM router endpoints](https://openrouter.ai/api/v1/models/z-ai/glm-5.3-flash/endpoints) | We used Fireworks because it listed `structured_outputs` and supported the requested output limit. Z.AI listed `response_format` without `structured_outputs`. |
| [Kimi model list](https://platform.kimi.ai/docs/models) | Kimi K3 uses model ID `kimi-k3`. |
| [Kimi reasoning effort](https://platform.kimi.ai/docs/guide/use-reasoning-effort) | K3 supports `low`, `high` and `max`. We requested `high` through OpenRouter. |
| [Kimi router endpoints](https://openrouter.ai/api/v1/models/moonshotai/kimi-k3/endpoints) | We used Moonshot AI's `moonshotai/mxfp4` endpoint for structured outputs and recorded its token prices. |
| [OpenRouter provider selection](https://openrouter.ai/docs/guides/routing/provider-selection) | Requests restrict endpoints with `only`, `allow_fallbacks: false` and `require_parameters: true`. Provider suffixes select specific endpoint variants. |
| [OpenRouter reasoning](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens) | We set `reasoning.effort: high`. Reasoning tokens count toward the output limit. The setting alone does not measure how much computation the provider used. |

The runner checks the returned model and provider against the
[configuration](config.json).
