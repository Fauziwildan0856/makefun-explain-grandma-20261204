"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt, reads it back,
and verifies the competition gate: UTF-8 text of 1 to 280 characters,
not only whitespace. Exits non-zero on any failure.

Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, think of a village fair: people team up with clever robot "
    "helpers to build inventions, then enter them in contests "
    "where everyone can watch the judging. The best ones win a little "
    "prize money \u2014 like a talent show, but the robots do the heavy lifting."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    # Read back and verify the gate.
    with open(entry_path, "r", encoding="utf-8") as f:
        text = f.read()

    if text != ENTRY_TEXT:
        print("error: entry.txt does not match the entry text", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 280):
        print(
            f"error: entry is {len(text)} characters, must be 1-280",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    print(f"Wrote {entry_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
