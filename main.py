#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt.
"""

import os

JOKE = "After 312 stand-ups, I still don't know what half my team does, including me."


def main() -> None:
    assert 1 <= len(JOKE) <= 199, f"joke must be 1-199 chars, got {len(JOKE)}"
    assert JOKE.count(".") == 1 and "\n" not in JOKE, "joke must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == JOKE, "entry.txt content does not match JOKE"


if __name__ == "__main__":
    main()
