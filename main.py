#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting -- to
/output/entry.txt. The line must be a single line of UTF-8 text, 1 to 140
characters, not only whitespace. Nothing else is entered; nothing but the
line is judged.
"""

import os

# One warm, named scene: a smoking washing machine at 9:20, a fireman who
# already knows the household by name, and the reveal that the speaker is
# Mrs. Patel herself. A specific time anchors it; it ends on the person.
EXCUSE = (
    "My washing machine started smoking at 9:20 and the fireman said "
    "'not again, Mrs. Patel' \u2014 I'm Mrs. Patel."
)


def main() -> None:
    line = EXCUSE.strip()
    if not line:
        raise SystemExit("excuse is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"excuse is {len(line)} characters, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts the file's characters, and the
    # judge reads the text exactly as submitted, so the file holds the line
    # alone, byte for byte.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    # Read it back: the gate reads exactly these bytes, so confirm the file
    # on disk is the one line we meant to enter.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise SystemExit("written entry does not match the excuse")


if __name__ == "__main__":
    main()
