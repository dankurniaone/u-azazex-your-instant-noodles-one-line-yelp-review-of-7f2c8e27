import os

LINE = (
    "One star as a guest. He checked in at 2:14 a.m., flooded my 400 ml room, "
    "ate the furniture, left my seasoning packet in the sink, "
    "then asked if breakfast was included."
)


def main():
    assert 1 <= len(LINE) <= 199, "entry must fit the 1-199 character gate"
    assert "\n" not in LINE and "  " not in LINE, "entry must stay one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
