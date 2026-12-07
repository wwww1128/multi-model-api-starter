# multi-model-api-starter

Switch between Claude, GPT, DeepSeek and other LLMs with **one OpenAI-compatible API key** — no separate subscription for every model.

Most AI subscriptions lock you to one model, one chat UI, and a fixed monthly fee whether you use it or not. If your work changes from task to task (code in the morning, docs in the afternoon, bulk processing at night), that model breaks down quickly.

This repo is a small, runnable starter that shows the alternative: keep your code exactly the same, and make the model a config value.

## Quick start

### 1. Get an API key

You need a key from any OpenAI-compatible provider (see Compatible providers below). Keep it secret — treat it like a password.

### 2. Set up the example

```bash
git clone https://github.com/wwww1128/multi-model-api-starter.git
cd multi-model-api-starter
cp .env.example .env
# edit .env and paste your key + base URL
```

### 3. Run it

Python:

```bash
cd examples/python
pip install openai python-dotenv
python main.py
```

Node.js:

```bash
cd examples/node
npm install
node main.js
```

Now change one line — the `model` value — and run it again. Same key, same code, different model.

## Switch models by changing one string

```python
# coding / code review
model = "claude-sonnet-4.5"

# general writing, docs, summaries
model = "gpt-5"

# high-volume, cost-sensitive tasks
model = "deepseek-chat"
```

Model choice becomes a config decision, not a purchasing decision.

## Which model for which task?

| Task | A good default | Why | Watch out for |
|---|---|---|---|
| Code generation & review | Claude | Strong reasoning about code and edge cases | Can be more cautious / verbose |
| Docs, READMEs, general writing | GPT | Fast, consistent all-round output | Check facts for niche topics |
| Bulk tasks: test data, classification, log summaries | DeepSeek or another lower-cost model | Per-token pricing makes volume affordable | Reasoning depth is lower than frontier models |
| Learning / translation | GPT or Gemini | Broad language coverage | Quality varies a lot by language pair |

No model is best at everything — that is exactly why being able to switch matters.

## Cost: subscription vs pay-as-you-go

- **Subscription:** a fixed monthly fee per provider, whether you used it 3 times or 300 times, usually with message / usage caps.
- **API:** you pay per token for what you actually call. A quiet week costs almost nothing; a busy week scales up.

Practical tips that keep API costs under control:

1. Log every call (model, tokens, task) — most providers show this in their dashboard.
2. Set a per-key spending cap so a runaway script cannot surprise you.
3. Route bulk work to a cheaper model first, and only escalate hard cases to a frontier model.

## Works with your editor

The same key and base URL can be pasted into tools that accept a custom OpenAI-compatible endpoint, for example Cursor, Claude Code, Continue and CC Switch. There is a step-by-step illustrated guide for CC Switch in the resources below.

## Troubleshooting

- **401 Unauthorized** — the key is wrong, revoked, or the base URL does not match the provider that issued the key.
- **429 / rate limit** — you are calling too fast or your balance / quota is exhausted. Slow down, check your balance, and check the per-key cap.
- **Model not found** — model names differ between providers. Fetch the provider's model list first instead of guessing names.
- **Key leaked** — revoke it in the provider dashboard and issue a new one. Never commit a real key to git: keep it in `.env` and add `.env` to `.gitignore` (already done in this repo).

## Compatible providers

Any provider that exposes an OpenAI-compatible endpoint works with these examples, for example:

- OpenAI (official)
- Anthropic (official, via its compatible endpoint)
- OpenRouter
- SubRouter — illustrated setup guide: https://subrouter.gitbook.io/subrouter-bystryi-start/

Pick based on the models you need, pricing you can verify in the provider's own dashboard, and payment methods that work in your region. This repo does not benchmark providers and makes no pricing claims — prices change, check them at the source.

## Resources

- Illustrated step-by-step setup guide (EN/RU and other languages): https://subrouter.gitbook.io/subrouter-bystryi-start/
- OpenAI API reference: https://platform.openai.com/docs

## License

MIT — see `LICENSE`.
