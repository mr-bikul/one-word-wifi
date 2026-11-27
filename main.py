#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun entry.

Writes one word describing the Wi-Fi to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires UTF-8 text of 1-20 characters, not whitespace-only.
"""
import os
import sys

WORD = "Unfaithful"


def main() -> int:
    if "\n" in WORD or "\r" in WORD:
        print("entry must be a single word on one line", file=sys.stderr)
        return 1
    text = WORD.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 20:
        print(f"entry is {len(text)} characters, over the 20 limit", file=sys.stderr)
        return 1
    if len(text.split()) != 1:
        print("entry must be exactly one word", file=sys.stderr)
        return 1
    if not text.isalpha():
        print("entry must be letters only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
