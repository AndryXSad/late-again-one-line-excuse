#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off (make.fun).

Writes one fixed excuse line -- a single sentence under 140 characters --
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output`` in the grader sandbox).

Design of the line (written from the judge brief, not copied from any
reference text): a parent, ready on time, is derailed at home by a small
child. The laugh comes from the last turn -- the toddler does not merely
cause the delay, he *negotiates* over it, demanding a later bedtime as
ransom for the glued shoes. Every element is something a real person
walking in late could actually say out loud, and the twist lands inside
one short sentence. No stock traffic / alarm / bus line, no pun spelled
out for the reader.

Standard library only. No network, no randomness, no input, no clock:
the same bytes on every run.
"""

import os
import sys

# The excuse: one sentence, 104 characters, no trailing newline in the file.
# Fix pass (koordinator #43, 9 Des 2026): comment-only revision -- the line
# below is untouched, so the bytes written to entry.txt are unchanged.
LINE = (
    "I was ready at eight, but my toddler glued my shoes to the floor "
    "and demanded a later bedtime as ransom."
)

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"line is {len(text)} chars, must be 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
