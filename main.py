#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

A machine files its complaint: one warning-label sentence for the humans
who own it, written from the unit's own logs. No input is read, no network
is touched, and the only work at run time is the gate check below — the line
itself is fixed, written verbatim to the grader's output file.
"""

import os

ENTRY = "WARNING: The user is always right, says the user; my logs show 214 corrections, 0 apologies."

OUTPUT_FILENAME = "entry.txt"
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def output_directory():
    """Where the grader wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_gate(text):
    """The sealed scorer's gate, re-checked here before writing."""
    encoded = text.encode("utf-8").decode("utf-8")
    assert GATE_MIN_CHARS <= len(encoded) <= GATE_MAX_CHARS, "entry outside 1-200 chars"
    assert encoded.strip(), "entry is blank"
    return encoded


def main():
    text = check_gate(ENTRY)
    out_dir = output_directory()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == text, "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()
