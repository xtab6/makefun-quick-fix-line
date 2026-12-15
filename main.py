#!/usr/bin/env python3
"""Write one status line: a quick fix that quietly became a rewrite."""

from pathlib import Path

LINE = (
    "Day 3: ✅ quick fix shipped. I changed one line, then the 38,412 "
    "lines that disagreed with it — the codebase is unanimous now."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 280
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
