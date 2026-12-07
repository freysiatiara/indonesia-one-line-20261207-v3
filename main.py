#!/usr/bin/env python3
"""Indonesia in One Line — v3 entry.

Writes the winning one-liner to /output/entry.txt. Python standard
library only; deterministic: the same bytes on every run.

The line is the pairwise + panel winner (C5) of 15 fresh candidates built
from the Best Version So Far (v1, R1 #723/2396) keeping its winning arc —
vivid sensory hook, superlative, human warmth, book-the-flight call —
with micro-patches only: one single unforgettable image (a Komodo dragon
crossing a pink-sand beach) instead of v1's three stacked images, so
every word carries weight and the line reads in one breath.
"""

import os

ENTRY = (
    "On Komodo a dragon the size of a door crosses the pink-sand beach "
    "in front of you, and the ranger just grins \u2014 book the flight, "
    "the rest sorts itself out."
)

MAX_ENTRY_CHARS = 280


def validate(entry):
    """Refuse an entry the sealed scorer would reject (gate: 1-280 chars)."""
    if not 1 <= len(entry) <= MAX_ENTRY_CHARS:
        raise SystemExit(
            "entry is %d chars, outside the 1-%d gate" % (len(entry), MAX_ENTRY_CHARS)
        )


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(out_path, 0o644)
    print("%s (%d chars)" % (ENTRY, len(ENTRY)))


if __name__ == "__main__":
    main()
