#!/usr/bin/env python3
"""Entry writer for the one-line sales pitch bounty.

The pitch sells a life jacket to a whale: a customer who plainly has no
use for the product's stated purpose, so the close leans on the one
feature a whale might actually want -- pockets. This program exists to
place that single line, byte for byte, into /output/entry.txt.
"""

from pathlib import Path

# The sales line itself, kept to a single sentence and written out
# with no newline tacked onto the end.
PITCH = (
    "This life jacket is thirty dollars, and for a whale it is less "
    "about floating and more about finally having pockets."
)

# Bounty rule: the entry must be non-empty and at most 199 characters.
MAX_CHARS = 199

DESTINATION = Path("/output/entry.txt")


def check_pitch(text: str) -> None:
    """Refuse to write anything that breaks the entry rules."""
    if not text:
        raise SystemExit("pitch is empty; nothing to submit")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"pitch runs {len(text)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    check_pitch(PITCH)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    # Write raw text with no newline appended so the file matches exactly.
    DESTINATION.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
