#!/usr/bin/env python3
"""The Solana One-Liner Open.

Writes a single line pitching Solana to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Python 3 standard library only, no
network, deterministic.
"""

import os
import sys

ENTRY = "Solana settles your payment before the barista finishes saying your name wrong."
MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry fails the 1-200 character gate")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("entry must be non-blank text without edge whitespace")

    out_target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = (
        out_target
        if out_target.endswith(".txt")
        else os.path.join(out_target, "entry.txt")
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Verify the gate on what was actually written: 1-200 characters of
    # UTF-8 text, not only whitespace, byte-identical to the line above.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the selected line")
    if not 1 <= len(written.rstrip("\n")) <= MAX_CHARS:
        raise ValueError("written entry fails the 1-200 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
