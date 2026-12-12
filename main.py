import os

LINE = (
    "Five stars. I'm the only thing in this kitchen with an expiry date "
    "he respects. He threw out the milk at midnight, then ate me at "
    "2:40 a.m. three months past mine."
)


def main():
    assert 1 <= len(LINE) <= 199, "entry must fit the 1-199 char gate"
    assert "\n" not in LINE and "  " not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
