"""
AI Email Summarizer
-------------------
Reads emails (plain .txt files) and uses Claude to extract:
- 1-2 sentence summary
- Category (work / personal / marketing / financial / social / other)
- Priority (high / medium / low)
- Action items list

Usage:
    python summarize.py [folder]

Default folder: ./sample_emails
Output: ./output.json
"""

import json
import os
import sys
from pathlib import Path

from anthropic import Anthropic

client = Anthropic()  # reads ANTHROPIC_API_KEY from environment

MODEL = "claude-haiku-4-5-20251001"

PROMPT = """You are an email triage assistant. Read the email below and return JSON with:
- summary: 1-2 sentence neutral summary
- category: one of [work, personal, marketing, financial, social, other]
- priority: one of [high, medium, low]
- action_required: true or false
- action_items: array of short action strings (empty array if none)
- sender_name: best guess at sender's display name

Email:
---
{email_content}
---

Return ONLY a valid JSON object, no markdown fences, no other text."""


def summarize_email(content: str) -> dict:
    response = client.messages.create(
        model=MODEL,
        max_tokens=600,
        messages=[{"role": "user", "content": PROMPT.format(email_content=content)}],
    )
    text = response.content[0].text.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
        text = text.strip()
    return json.loads(text)


def process_folder(folder: Path) -> list[dict]:
    results = []
    files = sorted(folder.glob("*.txt"))
    if not files:
        print(f"⚠️  No .txt files found in {folder}")
        return results

    print(f"📧 Processing {len(files)} emails from {folder}...\n")
    for email_file in files:
        content = email_file.read_text(encoding="utf-8")
        try:
            result = summarize_email(content)
            result["file"] = email_file.name
            results.append(result)
            print(f"  ✓ {email_file.name}")
            print(f"    Priority: {result['priority']:6}  Category: {result['category']}")
            print(f"    {result['summary']}\n")
        except Exception as e:
            print(f"  ✗ {email_file.name}: {e}\n")
    return results


def main() -> int:
    if "ANTHROPIC_API_KEY" not in os.environ:
        print("❌ ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key.")
        return 1

    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "sample_emails")
    if not folder.exists():
        print(f"❌ Folder not found: {folder}")
        return 1

    results = process_folder(folder)
    output = Path("output.json")
    output.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"✅ Done. {len(results)} emails processed → {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
