"""Instant noodles' one-line Yelp review, round 3.

The packet rates the 2 a.m. ritual it gets boiled for: this time the
owner is not even eating first, he is using the steam as skincare.
"""

import os

LINE = (
    "Three stars. He held his face over my steam for 40 seconds and "
    "called it skincare. At 2:17 a.m. I am a $0.30 spa treating a man "
    "who won't sleep."
)


def main() -> None:
    # Gate: one line of 1-199 characters, no double spaces, no newlines.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
