"""One-Line Robot Wedding Vows - make.fun micro-bounty entry.

Writes the single vow line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only, no network, deterministic.
"""

import os
import sys

LINE = "I promise to love you through every firmware update and low-battery warning, and to always let you have the last charging cable."

MAX_LENGTH = 160


def main() -> int:
    if not LINE:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(LINE) > MAX_LENGTH:
        print(
            "error: entry is %d characters, over the %d limit" % (len(LINE), MAX_LENGTH),
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if "\u2014" in LINE:
        print("error: entry must not contain an em-dash", file=sys.stderr)
        return 1
    if "!" in LINE:
        print("error: entry must not contain '!'", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in LINE):
        print("error: entry must not contain control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
