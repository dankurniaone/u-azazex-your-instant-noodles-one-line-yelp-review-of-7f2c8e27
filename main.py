import os

LINE = (
    "Two stars. I'm his emergency contact since 2023; at 2:09 a.m. "
    "he called me from the pantry, three feet away, and I answered by boiling."
)


def main():
    assert 1 <= len(LINE) <= 199, "line outside the 1-199 gate"
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
