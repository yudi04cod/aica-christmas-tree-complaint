#!/usr/bin/env python3
"""Aica — One Line: The Christmas Tree's Complaint on Christmas Morning.

make.fun competition:
u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): exactly one line, at most 200 characters,
UTF-8, no trailing newline, so reruns are byte-identical.
Python standard library only; no network, no randomness.

The line is spoken by the tree itself on Christmas morning. It
stacks concrete grievances — the crooked star, 47 baubles, the
cat, an empty water bowl, all since December 1st — then lands
the twist in the final words: the credit goes to Santa.
"""

import os
import sys

LINE = (
    "Since December 1st I've held your crooked star, 47 baubles "
    "and the cat on an empty water bowl — and at 6 a.m. you tore "
    "the presents open and thanked Santa."
)

MAX_CHARS = 200


def check(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"length {len(line)} outside 1..{MAX_CHARS}")
    if any(ch in line for ch in "\n\r\t"):
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise SystemExit("no control characters allowed")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry must be valid UTF-8: {exc}") from exc
    if line != line.strip() or "  " in line:
        raise SystemExit("no leading/trailing or double spaces")
    if line.startswith(('"', "'")) or line.endswith(('"', "'")):
        raise SystemExit("no wrapping quotes")
    # The complaint must keep its specific grievances and its twist.
    for needle in ("December 1st", "crooked star", "47 baubles",
                   "cat", "empty water bowl", "6 a.m."):
        if needle not in line:
            raise SystemExit(f"missing grievance: {needle}")
    if not line.endswith("thanked Santa."):
        raise SystemExit("the twist must land in the last words")
    if "I've held" not in line:
        raise SystemExit("the tree must speak in first person")


def main() -> int:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"{len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
