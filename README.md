# Piggy

Books that close themselves. Piggy takes a small business's raw files (bank CSVs, Stripe payout reports, bills, invoices and receipts), matches every bank line to the evidence behind it and leaves only the real questions for the accountant to review.

Built for the ALFRD Hackathon, Alfrd x Cognition "Agents in the Middle" track. Main route **Close**, with **Advise** through the Piggy chat. Client: **Larkhall Coffee Roasters Ltd** from the Keane & Keith pack.

## How it fits together

- **Backend:** [StealthOperation/Piggy_AI](https://github.com/StealthOperation/Piggy_AI). It reads the raw client files, explains every bank line, builds the nine VAT boxes, raises flags and runs Fiona's 24 checks. Its results are committed in `out/<quarter>/*.json`.
- **Frontend (this repo):** a static page that loads those committed JSON files from GitHub at runtime, so it always shows the backend's latest committed close. Every figure links back to the original file and row in the backend repo.

## What's on the page

- **Landing.** Opening the site shows the landing page with an upload. When you drop files or a folder, Piggy recognises each file (bank, Stripe, bill, invoice, receipt, email, voice note) and checks it against the close agent's latest run, then opens the dashboard. Files the run has not seen are listed as new, to be picked up by the next `make open`. **Open Larkhall's close** (or `#close` in the URL) goes straight to the dashboard.
- **Top.** The client name, a switch between the worked quarter (Jun–Aug) and the open quarter (Sep–Nov), and a card for each VAT box. Piggy's mood follows invoice health: the share of bank lines explained, less a penalty for each open flag (3 points per high, 1 per medium, 0.25 per low). 85 and above is happy, 65 to 85 is calm, and below 65 is sad.
- **Box drill-down.** Click a box to see every record behind it, with its file and row or page. The worked quarter also shows the check against Tom's working papers.
- **Stripe payouts.** Pick a payout to see its sales, refunds and fees next to the matching bank line, plus every Stripe item.
- **Flags.** Each flag shows its reason, evidence and question, with Accept, Reject and Ask client buttons and an optional note. Decisions are saved in the browser and can be written straight to a `decisions.json` file (Chrome's file access) or downloaded. The format matches `out/decisions.json` in the backend, which the next `make open` applies.
- **This week.** What the new emails, WhatsApp messages and voice notes changed, each with the quoted source.
- **Checklist.** Fiona's 24 checks marked pass, needs review or n/a, with the reason for each.
- **Bank lines.** Every line and what explains it, searchable, with an "only unexplained" filter.

## Run it

Open https://rusli-aw.github.io/piggy/ or `web/index.html`. To point it at a local backend run, serve the backend's `out/` folder from the same origin and add `?data=out/` to the URL.

Build after editing `web/app.html`, `web/base.css` or `web/pig.html`:

```bash
python3 scripts/build.py
```

## Built today, reused, mocked

- **Built today:** everything in `web/` and `scripts/`, including the original pig SVG.
- **Reused:** our own backend results (StealthOperation/Piggy_AI), the Keane & Keith synthetic data pack (CC BY 4.0, "Keane & Keith synthetic data, Alfrd"), the Manrope font from Google Fonts, and `@elevenlabs/client` from jsDelivr when voice is turned on.
- **Not yet connected (the UI says so and does not fake it):** the n8n ask and decision webhooks, and the ElevenLabs voice agent.

## Config

Set these at the top of the script in `web/app.html`:

| Key | Purpose |
|---|---|
| `DATA_BASE` | Where the backend results live. Defaults to raw GitHub for StealthOperation/Piggy_AI `out/` |
| `N8N_ASK_WEBHOOK` | POST `{question, client, summary}` returns `{answer, open_box?, open_flag?}` |
| `N8N_DECISION_WEBHOOK` | POST of the full decisions object after each decision |
| `ELEVENLABS_AGENT_ID` | Conversational AI agent with the client tools `get_close_summary`, `open_box` and `open_flags` |

Keep real keys out of the repo and out of the demo recording.
