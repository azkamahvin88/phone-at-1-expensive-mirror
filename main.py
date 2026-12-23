"""Phone at 1%: The Funniest Excuse — one line, in the phone's own voice."""

LINE = (
    "I warned you at 20%, begged at 10%, "
    "so at 1% I'm clocking out as a very expensive mirror."
)


def write_entry() -> None:
    """Write the line where the grader reads it: /output/entry.txt."""
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs without a writable /output: keep the same artifact
        # beside the program so the smoke test can verify it.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
