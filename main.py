#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line — a funny, original excuse for being late —
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate (kit RULES.txt): the file must be UTF-8 text of 1 to 120
characters, a single line, not only whitespace.

Standard library only. No network, no randomness: the same line every run.
"""

import os
import sys

MAX_CHARS = 120

LINE = (
    "Sorry I'm late \u2014 my dog hid my keys, then sat on them, "
    "then looked me dead in the eye and did nothing."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Self-check before writing: single line, non-blank, within the cap.
    if not LINE or not LINE.strip():
        print("error: entry line is blank", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line is not a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: entry line is {len(LINE)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Round-trip re-read: confirm what landed on disk is what we meant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    text = written.rstrip("\n")
    if text != LINE:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    if written.count("\n") != 1 or len(text) > MAX_CHARS or not text.strip():
        print("error: written file fails the gate", file=sys.stderr)
        return 1
    # Byte-count check: the file on disk must hold exactly the line plus
    # its newline, so an encoding surprise cannot slip a different text past.
    if os.path.getsize(path) != len((LINE + "\n").encode("utf-8")):
        print("error: byte count does not match the line", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
