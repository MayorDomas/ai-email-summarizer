# AI Email Summarizer

A Python tool that reads emails and uses Claude (Anthropic) to automatically extract summaries, categorize them, detect priority, and pull out action items.

**Use cases:**
- Daily inbox triage — get summaries instead of reading 50 emails
- Customer support — auto-categorize incoming tickets
- Sales inbox — flag high-priority leads automatically
- Compliance — extract action items from regulatory communications

---

## How it works

1. Drop emails as `.txt` files into `sample_emails/` (or any folder)
2. Run `python summarize.py`
3. Get a structured `output.json` with summaries, categories, priorities, and action items

The script can be plugged into Gmail/Outlook via their APIs, or hooked into Make.com/n8n for full automation.

---

## Example output

```json
{
  "file": "email_01_urgent_client.txt",
  "sender_name": "Sarah Chen",
  "summary": "Client reports the production database is returning 500 errors since 14:30. Needs immediate response.",
  "category": "work",
  "priority": "high",
  "action_required": true,
  "action_items": [
    "Check database server status",
    "Reply to Sarah within 30 minutes",
    "Notify on-call team if issue confirmed"
  ]
}
```

---

## Tech stack

- **Python 3.10+**
- **Anthropic Claude API** (claude-haiku-4-5 — fast & cheap, ~$0.0003 per email)
- No other dependencies needed beyond the official `anthropic` SDK

---

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Add your API key
cp .env.example .env
# Edit .env and add your Anthropic API key

# Run
python summarize.py
```

---

## Cost estimate

| Volume / month | Approximate cost |
|---|---|
| 100 emails | ~$0.03 |
| 1,000 emails | ~$0.30 |
| 10,000 emails | ~$3.00 |
| 100,000 emails | ~$30.00 |

Using `claude-haiku-4-5`. Could swap to `claude-sonnet-4-6` for higher quality (~10x cost).

---

## Production deployment ideas

- **Gmail integration:** Schedule a script that reads new emails every 15 min via Gmail API
- **Slack notification:** Send high-priority summaries to a Slack channel
- **Make.com flow:** Trigger → Gmail → this summarizer → Notion database
- **Multi-language:** Already works in 50+ languages (Claude handles it natively)

---

## License

MIT — free to use, modify, sell.

---

Built by **Domantas Vilkeliškis** — [github.com/MayorDomas](https://github.com/MayorDomas)
For custom integrations: [fiverr.com/domantasv](https://www.fiverr.com)
