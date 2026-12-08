#!/usr/bin/env python3
"""Entry for make.fun's "The One Sentence Office Joke Off" bounty.

Writes one original office-life joke in exactly one sentence to
/output/entry.txt. Gate: 1-199 characters, UTF-8, not only whitespace.
"""

import os

ENTRY = (
    "Our Monday stand-up is the only meeting where fifteen people say "
    "'no blockers' while the meeting itself is the blocker."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
