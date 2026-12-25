import os

LINE = (
    "My resolution was no phone in bed; by 3 a.m. on Jan 1 I was "
    "emotionally invested in a man pressure-washing a driveway in Ohio."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
