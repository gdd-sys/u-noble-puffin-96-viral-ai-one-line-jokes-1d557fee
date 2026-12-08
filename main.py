#!/usr/bin/env python3
"""Viral AI One-Line Jokes (u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee).

Writes one original one-line joke about AI to /output/entry.txt.
Python 3.13 standard library only; no network, no external files.
"""

from pathlib import Path

JOKE = (
    "I asked the AI to fact-check itself, and it cited itself as a source "
    "\u2014 then gave itself five stars."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate wants exactly one line of 1-280 characters: fail loudly here
    # instead of shipping an entry the grader would reject.
    if not 1 <= len(JOKE) <= 280:
        raise SystemExit(f"joke is {len(JOKE)} characters, must be 1-280")
    if "\n" in JOKE or "\r" in JOKE:
        raise SystemExit("joke must be a single line")
    if not JOKE.strip():
        raise SystemExit("joke must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Exactly the joke, no trailing newline: the gate counts every character.
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")
    # Read back and verify: a silent partial write must fail loudly rather
    # than leave a truncated entry for the grader.
    if OUTPUT_PATH.read_text(encoding="utf-8") != JOKE:
        raise SystemExit(f"verification failed for {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
