import os

LINE = (
    "Two stars. He set a timer for my three minutes, then watched a "
    "12-minute video about productivity. I became soup with a deadline."
)


def main():
    assert 1 <= len(LINE) <= 199, "entry must fit the 1-199 character gate"
    assert "\n" not in LINE and "  " not in LINE, "one line, single spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
