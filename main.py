"""Write the one-line entry to /output/entry.txt (./entry.txt fallback)."""

import os

MAX_LINE_CHARS = 160  # gate: one line, 1-160 chars

LINE = 'Nine more minutes — tomorrow-me already agreed to take the blame.'


def main() -> None:
    assert 1 <= len(LINE) <= MAX_LINE_CHARS and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
