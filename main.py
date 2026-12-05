#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy sentence predicting what Bitcoin and AI agents do
next week to /output/entry.txt.
"""

import os

LINE = (
    "Next week Bitcoin reclaims $70,000, and the AI agents that called it "
    "dead in November quietly update their bios to "
    "'Bitcoin maximalist since 2026'."
)


def validate(text: str) -> None:
    """Enforce the competition gate: UTF-8, 1-280 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, over the 280 limit")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)  # echo the entry to stdout for the run log


if __name__ == "__main__":
    main()
