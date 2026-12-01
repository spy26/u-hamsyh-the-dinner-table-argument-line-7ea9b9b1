"""The Dinner Table Argument Line — writes the winning one-liner to entry.txt.

Deterministic, stdlib only, no network, no model calls. Writes exactly one
line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

ENTRY = "Every Eid, my uncle spoons sugar into his rendang, and my mother slides the sugar bowl out of reach like she's hiding evidence from the police."

# The entry is kept as one literal on purpose: the sealed scorer compares
# bytes, so the text must never be assembled from parts or formatted at
# runtime — any join/format slip would change the byte count and the joke.
# No trailing newline: the scorer's 1-180 gate counts it.


def main() -> int:
    # Gate, same as the sealed scorer: UTF-8 text, 1 to 180 characters,
    # not only white space, a single line.
    if not (1 <= len(ENTRY) <= 180) or "\n" in ENTRY or not ENTRY.strip():
        print("entry fails the 1-180 character single-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical to the
    # literal, otherwise the scorer would grade different bytes than we tested.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("entry.txt on disk differs from ENTRY literal", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
