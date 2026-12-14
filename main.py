"""A phone battery at 3% delivers its verdict."""

LINE = "I'm at 3% because you used my flashlight to look for me — twice — while I was in your hand."


def main() -> None:
    assert 1 <= len(LINE) <= 200 and len(LINE.split()) <= 25
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
