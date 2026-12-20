#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth
Snooze — make.fun entry.

Writes one alarm-clock line (1-139 characters) to /output/entry.txt:
the clock has already covered for its owner at the 9 a.m. meeting
while the owner negotiates with the blanket. Set MAKEFUN_OUTPUT_DIR
to redirect output locally.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Fifth snooze. I told your 9 a.m. meeting you're \"on your way\" — "
    "you're still in bed negotiating with the blanket."
)

MAX_CHARS = 139


def check(line: str) -> None:
    """Fail closed unless the line satisfies the bounty gate."""
    if not line.strip():
        raise ValueError("entry line is empty or whitespace only")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line without tabs")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows 1-{MAX_CHARS}"
        )
    line.encode("utf-8")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    check(LINE)
    if args == ["--check"]:
        # Gate-only mode: prove the line fits without writing output,
        # so a reviewer can validate the entry in a read-only sandbox.
        print(f"ok: {len(LINE)}/{MAX_CHARS} characters, single line")
        print(LINE)
        return 0
    if args:
        raise ValueError(f"unknown arguments: {' '.join(args)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    written = entry_path.read_text(encoding="utf-8")
    if written != LINE:
        raise ValueError("round-trip mismatch: file content differs from LINE")
    check(written)
    print(f"wrote {len(LINE)} characters to {entry_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
