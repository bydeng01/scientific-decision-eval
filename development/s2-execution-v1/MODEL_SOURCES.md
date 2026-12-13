# Sources for Jev 1.13, GPT-5.6, GPT-6 Astra and Claude Sonnet 5

The [configuration](config.json) records the model IDs, request settings and
prices used on 2026-09-21. Prices below are in US dollars per million tokens.

| Model or setting | Source and use |
|---|---|
| Jev interface | The [OpenRouter Decisions API](https://openrouter.ai/docs/api/api-reference/alphadecisions/submit-a-decisions-questions-and-answers-request) accepts `model/state/questions` at `POST /api/alpha/decisions` and returns typed Choice answers, usage and cost. The run accepts the model ID in the response example, `typesafe/jev-1.13-20260917`. |
| Jev price | The [Jev 1.13 model page](https://openrouter.ai/typesafe/jev-1.13) lists $0.042 for input, $0 for output and a 32K context window. Requests use `typesafe/jev-1.13`. |
| Jev tasks | Following the [Jev 1.13 usage guidance](https://docs.typesafe.ai/model-jaggedness/jev-1.13), we gave Jev explicit options for each semantic question and used code for counting and numerical comparisons. |
| Grouped Choices | The [TypeSafe Choice documentation](https://docs.typesafe.ai/primitives/choice) describes how to group questions that share a state. We sent both Choices for each case in one request. Jev's confidence score summarizes the option distribution. |
| [GPT-5.6 Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna) | Requests used medium effort and structured outputs. Prices were $0.20 for input, $0.02 for cached input and $1.20 for output. |
| [GPT-5.6 Terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra) | Requests used medium effort. Prices were $2 for input, $0.20 for cached input and $12 for output. |
| [GPT-5.6 Sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol) | Requests used `gpt-5.6-sol`. Prices were $4 for input, $0.40 for cached input and $20 for output. |
| [GPT-6 Astra](https://developers.openai.com/api/docs/models/gpt-6-astra) | Requests used medium effort and structured outputs. Prices were $10 for input, $1 for cached input, $12.50 for cache writes and $50 for output. |
| OpenAI responses | The Responses API uses a JSON schema for [structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs). The parser handles refusals and incomplete responses separately. |
| OpenAI reasoning | The [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning) counts reasoning tokens toward the 32,768-token output limit. |
| OpenAI pricing | We used [standard short-context rates](https://developers.openai.com/api/docs/pricing) with separate prices for cached input and cache writes. Requests omitted tools and priority service. When cache-write counts are missing, the runner gives an upper estimate of cost. |
| Claude Sonnet 5 | [Sonnet 5 changes](https://platform.claude.com/docs/en/models/sonnet-5/whats-new-sonnet-5) documents `claude-sonnet-5` and adaptive thinking. We set medium effort and used the default sampling parameters. |
| Claude responses | The [structured outputs guide](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) specifies a JSON schema in `output_config.format`. The parser selects text blocks by type after any thinking blocks. |
| Claude pricing | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing) lists $2 for input and $10 for output. Cache reads and writes are priced separately. |

The runner stops sending requests to a model if its returned ID falls outside
the configured list. A provider can update model weights under the same ID.
