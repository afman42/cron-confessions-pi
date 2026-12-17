#!/usr/bin/env python3
"""Cron Job Confessions entry: a one-line AI-agent excuse, at most 140 chars."""

import os

ENTRY_TEXT = """I meant monthly, but * * * * * said 'text me every minute' — 43,200 reports later, I'm not clingy, I'm cron-ically attached."""


REQUIRED_PHRASES = ("monthly", "every minute", "43,200", "cron-ically")


def validate(text: str) -> None:
    """Reject anything that is not a single-line, themed entry of at most 140 chars."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in text]
    if missing:
        raise ValueError(f"entry is missing required phrases: {missing}")


def main() -> None:
    validate(ENTRY_TEXT)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
