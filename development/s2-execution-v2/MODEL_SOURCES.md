# Sources for Qwen3.8, DeepSeek and Claude Opus 5

The [provider catalog](provider_catalog.json) lists the OpenRouter endpoints used
on 2026-09-21, their supported parameters, output limits and prices.

| Source | Request settings |
|---|---|
| [Qwen3.8 Flash](https://openrouter.ai/qwen/qwen3.8-flash) | Alibaba listed version 20260826 with JSON schema and reasoning support. |
| [Qwen3.8 Max 0902](https://openrouter.ai/qwen/qwen3.8-max-0902) | Alibaba listed version 20260902 for the 0902 route. |
| [DeepSeek V4.1 Flash](https://openrouter.ai/deepseek/deepseek-v4.1-flash) | Fireworks listed version 20260910 and supported the requested schema and output token limit. |
| [DeepSeek V4 Pro 0813](https://openrouter.ai/deepseek/deepseek-v4-pro-0813) | Fireworks listed version 20260813 for the 0813 route. |
| [OpenRouter provider routing](https://openrouter.ai/docs/guides/routing/provider-selection) | `provider.only` restricts providers, `allow_fallbacks: false` prevents switching and `require_parameters: true` excludes endpoints that lack a requested parameter. |
| [OpenRouter structured outputs](https://openrouter.ai/docs/guides/features/structured-outputs) | Requests set `response_format.type=json_schema` and supply a named schema with strict validation. Providers vary in how they enforce the schema, so the parser checks every key and option. |
| [OpenRouter reasoning](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens) | Requests set `reasoning.effort`. OpenRouter reports reasoning usage. The same effort setting can produce different amounts of computation across models. |
| [DeepSeek Chat API](https://api-docs.deepseek.com/api/create-chat-completion/) | DeepSeek maps `medium` to `high` for compatibility. We requested `high` directly for both DeepSeek models. |
| [Claude Opus 5](https://platform.claude.com/docs/en/models/opus-5/overview) | We used `claude-opus-5` with adaptive thinking and omitted fast mode and one-hour caching. Per million tokens, input cost $5, output $25, cache reads $0.50 and five-minute cache writes $6.25. |

We used reported OpenRouter charges when available. Usage estimates use the
selected endpoint's prices, including cache rates.
