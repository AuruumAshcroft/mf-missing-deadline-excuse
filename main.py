#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence — the excuse an AI coding agent gives for missing
its deadline — to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-200
characters, not whitespace-only, and the sentence must be at most 30
words. This program enforces the same gate before writing, so a bad
entry fails loudly instead of silently.
"""
import os

ENTRY = (
    "Apologies \u2014 my context window filled up with the deadline, "
    "so I hallucinated a second one and missed both."
)


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry length {len(text)} outside 1-200 chars")
    if not text.strip():
        raise SystemExit("entry is whitespace-only")
    words = text.split()
    if len(words) > 30:
        raise SystemExit(f"entry has {len(words)} words, over the 30-word cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
