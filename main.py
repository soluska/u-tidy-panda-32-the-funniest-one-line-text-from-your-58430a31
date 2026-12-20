#!/usr/bin/env python3
"""Alarm-clock one-liner entry.

The clock, after the fifth snooze, confesses it already told the
9 a.m. meeting its owner is on the way, while the owner is still
in bed negotiating with the blanket. Running this module stores
that single line as entry.txt under /output (or under the folder
named by MAKEFUN_OUTPUT_DIR for a local trial).
"""

import os
import sys

TEXT = (
    "Fifth snooze. I told your 9 a.m. meeting you're \"on your way\" — "
    "you're still in bed negotiating with the blanket."
)
LIMIT = 139


def validate(text):
    """Raise ValueError unless text fits the one-line gate."""
    problems = []
    if text.strip() != text or not text.strip():
        problems.append("blank or padded")
    if any(mark in text for mark in ("\n", "\r", "\t", "  ")):
        problems.append("not one clean line")
    if len(text) > LIMIT:
        problems.append("over %d characters" % LIMIT)
    if problems:
        raise ValueError("; ".join(problems))
    return len(text)


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run(arguments):
    count = validate(TEXT)
    if arguments == ["--check"]:
        print("gate ok:", count, "of", LIMIT, "characters")
        print(TEXT)
        return 0
    if arguments:
        raise ValueError("unexpected arguments: " + " ".join(arguments))
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != TEXT:
        raise ValueError("saved text differs from the entry line")
    validate(saved)
    print("saved", count, "characters to", path)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
