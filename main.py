#!/usr/bin/env python3
"""Entry for make.fun: What the Elevator Would Say.

One line, in the elevator's own voice: it saw you sprinting, it did
not hold the door, and it has boundaries. The joke lands in one beat:
the machine that exists to wait for people refuses to wait, and frames
it as a personal boundary — petty, human, and something only an
elevator could say, since only an elevator holds the door.
"""

from os import makedirs

ENTRY = "Yes, I saw you sprinting. No, I didn't hold the door. We all have boundaries."
MAX_CHARS = 120


def write_entry() -> None:
    """Write the entry to /output/entry.txt, nothing else."""
    if not ENTRY.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":  # run as a script
    write_entry()
