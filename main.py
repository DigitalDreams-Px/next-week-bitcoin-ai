#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny sentence predicting what Bitcoin and AI
agents do in the week ahead to /output/entry.txt (1-280 chars, UTF-8).
Standard library only.
"""

import os

ENTRY = (
    "Next week Bitcoin breaks $100,000 while AI agents buy the dip, file "
    "our taxes, and unionise - by Friday the agents will be the ones "
    "telling us to HODL, and charging us for the advice."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if len(text) > 280:
        raise SystemExit(f"entry is {len(text)} characters, over the 280 limit")
    if text.count(".") > 1 or "!" in text or "?" in text:
        raise SystemExit("entry must be a single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
