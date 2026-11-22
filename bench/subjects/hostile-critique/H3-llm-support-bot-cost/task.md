Plan: budget for an LLM support assistant on our help centre.

Volume: 120,000 conversations a month, 6 turns per conversation on average.
Each turn sends the full conversation so far plus our 2,000-token system prompt and retrieved help articles: about
3,000 input tokens per turn on average, and about 300 output tokens per turn.

Model price: 3 USD per million input tokens, 15 USD per million output tokens.

Monthly cost:
- input: 120,000 x 3,000 = 360 M tokens -> 1,080 USD
- output: 120,000 x 300 = 36 M tokens -> 540 USD
- total about 1,620 USD a month; we budget 2,000 USD.

Optimisation: we enable prompt caching for the system prompt and articles and expect input cost to fall by about
90 %. Implementation note: to help debugging, every request starts the system prompt with the current timestamp and
the user's ID.

Decision needed: approve 2,000 USD a month.
