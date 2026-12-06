#!/usr/bin/env python3
"""Hot Take — one line, one unhedged sentence about AI coding agents.

Writes the chosen hot take to /output/entry.txt and self-checks it:
UTF-8, 1-199 characters, exactly one sentence, not whitespace-only.
Deterministic: fixed literal, no network, clock, randomness or input.
"""

import os
import sys

LINE = (
    "No one reviews AI-generated code: teams merge 500-line "
    "diffs they never read and call the green checkmark a code review."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(line: str) -> None:
    if not line or not line.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if not 1 <= len(line) <= 199:
        raise SystemExit(
            "entry must be 1-199 characters, got %d" % len(line)
        )
    # Exactly one sentence: a single terminal full stop, no other
    # sentence-ending punctuation inside the line.
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if "?" in line or "!" in line:
        raise SystemExit("entry must be exactly one sentence")
    line.encode("utf-8")


def main() -> int:
    self_check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
