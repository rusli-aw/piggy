# Task for Devin

Piggy is a static frontend over the backend results in StealthOperation/Piggy_AI `out/`. Edit `web/app.html` (plus `base.css` and `pig.html`); `scripts/build.py` assembles `web/index.html`. Read `README.md` first.

Hard deadline is 15:00 London time today, so make small, safe changes and keep the app working after every commit.

## Rules

- Do not change the visual style (pink palette, Manrope font, pill buttons) or the pig SVG, except where a task below says to.
- Keep matching deterministic and in the browser. No LLM does arithmetic.
- Never present something mocked as working. If a feature isn't connected, the UI must say so.
- After each change, run `python3 scripts/build.py`, open the page, switch between both quarters and every tab, and check the console has no errors.
- Record every task you complete in `README.md` under "Built today".

## Tasks, in priority order

1. **n8n ask webhook.** Build an n8n workflow: Webhook, then an LLM node that answers only from the posted `summary`, then a Respond node returning `{answer, open_box?, open_flag?}`. If the summary cannot support an answer, it must return a `handoff` for Fiona and not guess. Put the URL in `CONFIG.N8N_ASK_WEBHOOK`.
2. **n8n close webhook.** On each run, save the results (Google Sheet or file) and email Fiona the list of lines that need evidence. This is the n8n challenge's "two tools for a recurring task".
3. **ElevenLabs agent.** Create the agent with the client tools listed in the README and put its id in `CONFIG.ELEVENLABS_AGENT_ID`. Test one voice question that opens a bank line.
4. **Pages.** Make sure https://rusli-aw.github.io/piggy/ shows both quarters.
5. **Optional:** a "Send to Fiona" n8n flow that emails the decisions file and saves it to Google Drive.
