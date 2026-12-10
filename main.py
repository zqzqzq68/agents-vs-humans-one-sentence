#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry for the make.fun bounty
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

The program writes one English sentence to /output/entry.txt. The sentence
takes a side on whether AI agents or humans will ship better everyday apps
by the end of 2027, and gives a concrete reason why. The run is fully
deterministic: every run writes exactly the same bytes, with no network,
no randomness and no input files.
"""

from __future__ import annotations

import os
import sys

# The entry: one sentence, 179 characters, one terminal full stop.
SENTENCE = "Agents will ship better everyday apps by the end of 2027, because they turn every user's stumble into a fix overnight, while human teams are still scheduling the meeting about it."

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(sentence: str) -> None:
    """Check the sentence against the bounty gate before writing it."""
    if not sentence or not sentence.strip():
        raise ValueError("entry sentence is empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry sentence must be a single line")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry sentence is {len(sentence)} characters, over the "
            f"{MAX_CHARS} limit"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    sentence.encode("utf-8")


def main() -> int:
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != SENTENCE:
        raise ValueError("round-trip check failed: entry.txt differs")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
