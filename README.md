# Piggy

Books that close themselves. Piggy takes a small business's raw files (bank CSVs, Stripe payout reports, bills, invoices and receipts), matches every bank line to the evidence behind it and leaves only the real questions for the accountant to review.

Built for the ALFRD Hackathon, Alfrd x Cognition "Agents in the Middle" track. Main route **Close**, with **Advise** through the Piggy chat. Client: **Larkhall Coffee Roasters Ltd** from the Keane & Keith pack.

## Who it's for

- **Fiona (reviewer)** gets a bank rec that ties to the penny, Stripe payouts split into sales, refunds and fees, a list of lines with no evidence, and a review queue where her decisions are recorded.
- **Maya (client)** asks Piggy questions by chat or voice and sees the source rows behind each answer.

## Live site

https://rusli-aw.github.io/piggy/ is deployed by `.github/workflows/pages.yml` on every push to `main`.

## Run it

Open `web/index.html` in a browser. Click **Use Larkhall sample** and then **Close the books**.

To rebuild after editing `web/src.html`:

```bash
python3 scripts/build.py
```

To regenerate the sample from the data pack:

```bash
python3 scripts/build_sample.py <path-to-keane-keith-pack> data/sample.json
python3 scripts/build.py
```

## How matching works (deterministic, runs in the browser)

| Bank line | Matched when |
|---|---|
| `STRIPE PAYMENTS UK LTD` | A Stripe payout has the same date and the same net amount |
| Has a reference such as `LCR-1223` or `VC-2026-10` | An uploaded file name contains that reference |
| `TILLPOINT SETTLEMENT` | A TillPoint export for that month is uploaded |
| `THAMESIDE CARD SERVICES` | A card statement is uploaded |
| Rent, salaries, HMRC, loan, bank fees, market cash and pitch | A standing rule explains it (shown in the UI) |
| Anything else | Flagged as missing evidence |

Invoice health is the share of bank lines that are matched. Piggy's mood follows it: 85% and above is happy, 65 to 85% is calm, and below 65% is sad. Piggy turns alarmed while a suspected phish is on hold.

## Built today, reused, mocked

- **Built today:** everything in `web/` and `scripts/`, including the matching logic, the UI and the pig illustration (an original SVG).
- **Reused:** the Keane & Keith synthetic data pack (CC BY 4.0, "Keane & Keith synthetic data, Alfrd"). The Manrope font comes from Google Fonts. `@elevenlabs/client` is loaded from jsDelivr when voice is turned on.
- **Not yet connected (the UI says so and does not fake it):**
  - n8n ask, close and decision webhooks
  - the ElevenLabs voice agent
  - receipt photo reading (planned as an n8n vision step)
- **Review queue items** are hand-entered from real pack files (`this-week/` and the client email folder). Decisions are saved in the browser, and also sent to n8n when that webhook is set.

## Config

Set these at the top of the script in `web/src.html`:

| Key | Purpose |
|---|---|
| `N8N_ASK_WEBHOOK` | POST `{question, client, summary}` returns `{answer, open?:[{kind:'line'\|'payout', id}], handoff?:{title, question}}` |
| `N8N_CLOSE_WEBHOOK` | POST of the close results after each run |
| `N8N_DECISION_WEBHOOK` | POST `{item_id, decision, at, by}` |
| `ELEVENLABS_AGENT_ID` | Conversational AI agent. Register the client tools `get_close_summary`, `open_bank_line`, `open_payout` and `flag_for_fiona` on it |

Keep real keys out of the repo and out of the demo recording.
