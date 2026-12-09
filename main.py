#!/usr/bin/env python3
"""Late Again: write one funny excuse for arriving late.

The program writes a single line to /output/entry.txt (or to the
directory named by $OUTPUT_DIR). Before writing it validates the line:
exactly one line, 1 to 140 characters, and none of the stock excuse
words the judge calls stale.
"""

import os
import sys

LINE = "I left on time, but the lift stopped at every floor to pick up people who were even later than me."
MAX_CHARS = 140
STALE_WORDS = ("traffic", "alarm", "bus", "train")


def fail(message):
    print(f"rejected: {message}", file=sys.stderr)
    return 1


def main():
    line = LINE.strip()
    if not line:
        return fail("empty line")
    if "\n" in line or "\r" in line:
        return fail("more than one line")
    if len(line) > MAX_CHARS:
        return fail(f"{len(line)} characters exceeds the {MAX_CHARS} limit")
    lowered = line.lower()
    for word in STALE_WORDS:
        if word in lowered:
            return fail(f"stale word {word!r}")
    if "  " in line:
        return fail("double space in line")
    if line.count(".") != 1 or not line.endswith("."):
        return fail("line must be exactly one sentence ending with a period")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
