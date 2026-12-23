"""Empty-mug 3 PM text entry.

Writes exactly one text message to /output/entry.txt when that directory
is available (the judging sandbox), otherwise to ./entry.txt locally.
"""
import os

LINE = (
    "3 PM check-in: I'm empty, your 2 PM coffee is a memory, and that "
    "spreadsheet won't fear itself. Refill me before we both start buffering!"
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
