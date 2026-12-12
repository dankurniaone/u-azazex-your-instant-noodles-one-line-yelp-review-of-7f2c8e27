#!/usr/bin/env python3
"""One-line Yelp review from a pack of instant noodles, written to entry.txt."""
import os

LINE = (
    "Two stars. He read my instructions like a contract, then used half "
    "the seasoning 'to be healthy.' At 2:07 a.m. In a mug. Over his tax return."
)


def main():
    assert 1 <= len(LINE) <= 199, "line must fit the 1-199 character gate"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
