import os

LINE = (
    "Five stars. I sat in the drawer labelled 'for emergencies' since 2023. "
    "Tonight is a Tuesday. I have been promoted."
)


def main():
    assert 1 <= len(LINE) <= 199, "line outside the 1-199 gate"
    assert "\n" not in LINE and "  " not in LINE, "line must stay one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
