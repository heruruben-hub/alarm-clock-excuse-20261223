#!/usr/bin/env python3
"""Write one funny line: an alarm clock's excuse for not waking you."""
import os
from pathlib import Path

ENTRY = (
    "I did ring at 7:00, then you whispered 'five more minutes' in your "
    "sleep — I filed it as a legal amendment, snoozed myself, and woke at 7:41."
)
CAP = 160


def main() -> None:
    if not 1 <= len(ENTRY) <= CAP:
        raise ValueError(f"entry is {len(ENTRY)} characters, cap is {CAP}")
    if "\n" in ENTRY or "\r" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one line without surrounding whitespace")
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
