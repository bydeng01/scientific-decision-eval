# Model and interface sources

The [configuration](config.json) records the model IDs, request settings and prices used on 2026-09-21.

| Decision | Official source and use |
|---|---|
| Jev interface | [OpenRouter Decisions API](https://openrouter.ai/docs/api/api-reference/alphadecisions/submit-a-decisions-questions-and-answers-request): `POST /api/alpha/decisions`, `model/state/questions`, typed Choice answers, usage and reported cost. Its response example names `typesafe/jev-1.13-20260917`; this is the accepted returned ID for the prepared run. |
| Jev price | [Jev 1.13 model page](https://openrouter.ai/typesafe/jev-1.13): $0.042/M input and $0/M output, 32K context. The requested named route is `typesafe/jev-1.13`. |
| Jev workload division | [Jev 1.13 usage guidance](https://docs.typesafe.ai/model-jaggedness/jev-1.13): counting and mathematical comparisons belong in code; semantic questions use explicit scoped options. |
| Grouped Choices | [TypeSafe Choice documentation](https://docs.typesafe.ai/primitives/choice): submit questions sharing a state together; native confidence summarizes the option distribution. This supports one request for each two-Choice residual group. |
| Cost-sensitive comparator | [GPT-5.6 Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna): named model, medium effort, structured outputs; $0.20/M input, $0.02/M cached input and $1.20/M output. |
| Intermediate comparator | [GPT-5.6 Terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra): named model and supported medium effort; $2/M input, $0.20/M cached input and $12/M output. |
| GPT-5.6 frontier comparator | [GPT-5.6 Sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol): use the explicit `gpt-5.6-sol` ID; $4/M input, $0.40/M cached input and $20/M output. |
| Flagship comparator | [GPT-6 Astra](https://developers.openai.com/api/docs/models/gpt-6-astra): medium effort, structured outputs, $10/M input, $1/M cached input, $12.50/M cache writes and $50/M output. |
| OpenAI output contract | [Structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs): Responses JSON schema output; parser separately handles refusal and incomplete responses. |
| Reasoning allocation | [Reasoning models](https://developers.openai.com/api/docs/guides/reasoning): the 32,768-token output limit includes reasoning tokens. |
| OpenAI price accounting | [API pricing](https://developers.openai.com/api/docs/pricing): standard service, short context, separate cached input and cache-write rates. The runner sends no tools or priority tier. Missing cache-write quantities prevent an exact usage estimate; an explicit upper estimate remains available. |
| Cross-provider comparator | [Sonnet 5 changes](https://platform.claude.com/docs/en/models/sonnet-5/whats-new-sonnet-5): `claude-sonnet-5`, adaptive thinking and no non-default sampling parameters. Medium effort is set explicitly. |
| Claude response contract | [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs): `output_config.format` with a JSON schema. Text blocks are selected by type after any thinking blocks. |
| Claude price accounting | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing): Sonnet 5 is $2/M input and $10/M output, with cache reads and writes accounted separately. |

The runner checks each returned model ID against the allowed IDs in the configuration.
A mismatch stops further requests to that model. Named model IDs do not identify
an immutable set of weights.
