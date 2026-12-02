#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer entry for make.fun.

The program writes a single Indonesian one-liner to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Gate: 1-140 UTF-8 characters, exactly
one line, not only whitespace. Python 3, standard library only.

Final line (80 chars): "Tidak: air keran gratis, air botol tiga ribu,
air mata... tak bisa dibeli ulang." — a price ladder (free tap water,
Rp3k bottled water, priceless tears) that answers "no, and why" in one
breath, with the punchline on the one water money cannot buy back.
"""

import os
import sys

# Pass 2 revision — tightened the line: dropped "mineral" and the
# "satu-satunya air yang" filler, swapped the em-dash clause for an
# ellipsis beat. Same price ladder (gratis -> tiga ribu -> tak ternilai),
# same tears punchline, but now it lands in one breath instead of two.
# "air botol" is the everyday Indonesian word for bottled water.
LINE = "Tidak: air keran gratis, air botol tiga ribu, air mata... tak bisa dibeli ulang."

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not text:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: entry must be exactly one line", file=sys.stderr)
        return 1
    chars = len(text)
    if chars < 1 or chars > MAX_CHARS:
        print(f"gate failed: {chars} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {chars} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
