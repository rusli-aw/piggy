# Task for Devin

Piggy is a single-page frontend in `web/src.html`. `scripts/build.py` inlines `data/sample.json` into it and writes `web/index.html`. Read `README.md` first.

Hard deadline is 15:00 London time today, so make small, safe changes and keep the app working after every commit.

## Rules

- Do not change the visual style (pink palette, Manrope font, pill buttons) or the pig SVG, except where a task below says to.
- Keep matching deterministic and in the browser. No LLM does arithmetic.
- Never present something mocked as working. If a feature isn't connected, the UI must say so.
- After each change, run `python3 scripts/build.py`, open `web/index.html`, click **Use Larkhall sample** then **Close the books**, and check the console has no errors.
- Record every task you complete in `README.md` under "Built today".

## Tasks, in priority order

1. **n8n ask webhook.** Build an n8n workflow: Webhook, then an LLM node that answers only from the posted `summary`, then a Respond node returning `{answer, open, handoff}`. If the summary cannot support an answer, it must return a `handoff` for Fiona and not guess. Put the URL in `CONFIG.N8N_ASK_WEBHOOK`.
2. **n8n close webhook.** On each run, save the results (Google Sheet or file) and email Fiona the list of lines that need evidence. This is the n8n challenge's "two tools for a recurring task".
3. **ElevenLabs agent.** Create the agent with the four client tools listed in the README and put its id in `CONFIG.ELEVENLABS_AGENT_ID`. Test one voice question that opens a bank line.
4. **New-file test.** Load a file from `this-week/larkhall/` with no code change and show what Piggy reads and what it flags for a person.
5. **Optional: receipts.** Add an n8n vision step that reads `clients/larkhall/receipts/*.jpg` and returns `{file, merchant, date, amount, vat}`. Then match card lines by date and amount.
