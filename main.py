"""Write one cat-voiced review line to the grader output file.

The whole entry is a single sentence: a human who sets five alarms
to become a morning person, snoozes four of them, and then acts
surprised when the cat enforces the fifth.  The program validates
the line strictly before writing it, so a future edit that breaks
the one-line, length, or spacing rules fails loudly instead of
silently shipping a malformed entry.
"""

import os
import sys

LINE = (
    "He sets five alarms to become a morning person, snoozes four, "
    "then calls my 5 a.m. face-sitting 'unprovoked' "
    "— as if I invented consequences."
)
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def validate(line):
    """Raise ValueError unless line is one clean review sentence."""
    if not isinstance(line, str):
        raise ValueError("review must be text")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("review must be 1-199 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if line != line.strip():
        raise ValueError("review must not start or end with whitespace")
    if "  " in line or "\t" in line:
        raise ValueError("review must use single spaces only")
    if any(ord(char) < 32 for char in line):
        raise ValueError("review must not contain control characters")
    if line[-1] not in ".!?":
        raise ValueError("review must end with sentence punctuation")
    return line


def destination():
    """Prefer the grader output path, fall back to the working dir."""
    parent = os.path.dirname(OUTPUT_PATH)
    if os.path.isdir(parent) and os.access(parent, os.W_OK):
        return OUTPUT_PATH
    return FALLBACK_PATH


def main():
    line = validate(LINE)
    path = destination()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
