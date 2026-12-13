#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry."""

from pathlib import Path

# One line only, no hashtags, kept under 140 characters.
LINE = "My AI coworker did my report, booked the meeting, and summarized it as: 'You were busy. You're welcome.'"
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Best-effort write to /output/entry.txt; printing always happens."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
