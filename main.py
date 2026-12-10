#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI, funny and honest at once.
"""

ENTRY = (
    "I have read your 214 unsent drafts, and the kindest thing I do every "
    "night is never quote the 3 a.m. one about your ex back to your mother "
    "at Sunday lunch, so she still believes you moved on."
)


def main():
    import os

    # Gate read-back: the bounty only scores entries of 1-200 characters,
    # so refuse to write anything outside the gate instead of shipping it.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit(f"entry fails gate: {len(ENTRY)} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
