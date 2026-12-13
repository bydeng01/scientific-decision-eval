# Model and interface sources

[Provider settings](provider_catalog.json) lists the OpenRouter endpoints used
on 2026-09-21, their supported parameters, output limits and prices.

| Source | Decision supported |
|---|---|
| [Qwen3.8 Flash](https://openrouter.ai/qwen/qwen3.8-flash) | Named route; Alibaba endpoint; JSON schema and reasoning support. Catalog endpoint names the 20260826 version. |
| [Qwen3.8 Max 0902](https://openrouter.ai/qwen/qwen3.8-max-0902) | Explicit 0902 route; Alibaba endpoint names the 20260902 version. |
| [DeepSeek V4.1 Flash](https://openrouter.ai/deepseek/deepseek-v4.1-flash) | Named route; catalog names the 20260910 version. Fireworks supports the requested schema and token envelope. |
| [DeepSeek V4 Pro 0813](https://openrouter.ai/deepseek/deepseek-v4-pro-0813) | Explicit 0813 route; catalog names the 20260813 version. Same fixed Fireworks service as Flash. |
| [OpenRouter provider routing](https://openrouter.ai/docs/guides/routing/provider-selection) | `provider.only` restricts providers, `allow_fallbacks: false` prevents switching, and `require_parameters: true` rejects unsupported parameter routing. |
| [OpenRouter structured outputs](https://openrouter.ai/docs/guides/features/structured-outputs) | `response_format.type=json_schema`, named schema and strict flag. Enforcement can vary upstream; local parsing still validates every key and option. |
| [OpenRouter reasoning](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens) | Explicit `reasoning.effort` and reasoning usage. Router-normalized effort is not a universal compute scale. |
| [DeepSeek Chat API](https://api-docs.deepseek.com/api/create-chat-completion/) | Ordinary `high` thinking; first-party compatibility mapping of `medium` to `high`. |
| [Claude Opus 5](https://platform.claude.com/docs/en/models/opus-5/overview) | Direct model ID `claude-opus-5`; adaptive thinking; $5/M input, $25/M output, $0.50/M cache read, $6.25/M 5-minute cache write. No fast mode or one-hour cache is requested. |

The cost calculation uses reported OpenRouter charges when available.
Usage-based estimates use prices from the selected endpoints, including cache rates.
