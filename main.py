"""Your Alarm Clock's Resignation Letter, In One Line.

Reads the single-line resignation letter from entry.txt beside this
file and copies it unchanged to /output/entry.txt for the make.fun judge.
"""

import os
import sys


def read_entry():
    """Return the entry text from entry.txt next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        return f.read()


def main():
    entry = read_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print("wrote /output/entry.txt (%d chars)" % len(entry))


if __name__ == "__main__":
    text = read_entry()
    stripped = text.strip()
    if not (1 <= len(text) <= 199) or not stripped:
        print("entry invalid: must be 1-199 chars, not only whitespace", file=sys.stderr)
        sys.exit(1)
    print("entry valid: %d chars" % len(text))
    main()
