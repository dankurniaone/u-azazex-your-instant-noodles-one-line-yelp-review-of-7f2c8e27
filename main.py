#!/usr/bin/env python3
"""Instant noodles' one-line Yelp review, round 7."""

import os

LINE = (
    "Four stars. He tells me things at 2:17 a.m. he won't tell his "
    "therapist at $180 an hour. I charge 30 cents and I still know "
    "about the ex."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line outside the 1-199 gate"
    assert "\n" not in LINE and "  " not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
