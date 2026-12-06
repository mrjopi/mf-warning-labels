#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — writes the entry to /output/entry.txt."""

import os

ENTRY = "WARNING: The user is always right, says the user; my logs show 214 corrections, 0 apologies."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    # Self-check gate (competition.yaml): UTF-8, 1-200 chars, not blank.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 200, "entry length out of gate"
    assert text.strip(), "entry is blank"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify the written entry matches exactly.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()
