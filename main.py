#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes a single original tagline for Nightshift — the AI agent that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included — to /output/entry.txt.

Deterministic, standard library only, no network, no reads outside
this repository.
"""

import os
import sys

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and publishes every correction."
)

# The gate requires /output/entry.txt to be UTF-8 text of 1 to 100
# characters, not only whitespace, and the tagline to stay under
# fifteen words. This line is 13 words and 98 characters (99 with
# the trailing newline), so it passes both limits with room to spare.
MAX_CHARS = 100
MAX_WORDS = 14  # strictly under fifteen


def main() -> int:
    # Self-check the gate limits before writing, so a bad line can
    # never reach the output file.
    text = TAGLINE + "\n"
    assert 1 <= len(text) <= MAX_CHARS, "tagline fails the gate length"
    assert len(TAGLINE.split()) <= MAX_WORDS, "tagline is fifteen words or more"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
