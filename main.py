#!/usr/bin/env python3
# Fixer note: the smile lands because the kindness is unasked and specific.
# A stranger folding warm socks is concrete, not generic; the wink turns a
# chore into a shared joke, and the laundromat setting makes it feel like a
# real overheard moment rather than a written line.
"""One sentence that makes a stranger smile.

Writes one vivid sentence (at most 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The hinge: a stranger does a small, unasked kindness at the laundromat --
folding someone else's warm socks into pairs -- and then winks like they
have been neighbours for years, turning a chore into a tiny shared joke.
Warmth carries it; the wink is the wit, and the socks are the detail no
generic smile line would ever name.

Validation contract (checked before anything is written):
  * one sentence, at most 280 characters;
  * exactly one period, and it terminates the sentence;
  * no "!" or "?" terminators, no newlines, no double spaces;
  * the file on disk must round-trip byte-for-byte, entry + newline.
"""

import os
import sys

ENTRY = (
    "A stranger at the laundromat folded my warm socks into pairs before "
    "I even noticed the dryer had stopped, then winked like we had been "
    "neighbours for years."
)

MAX_CHARS = 280


def validate(entry):
    """Return an error string, or None when the entry is a valid one-liner."""
    if not entry:
        return "entry is blank"
    if len(entry) > MAX_CHARS:
        return "entry is %d characters, over the %d limit" % (
            len(entry),
            MAX_CHARS,
        )
    if entry.count(".") != 1 or not entry.endswith("."):
        return "entry must be exactly one sentence ending in a period"
    if any(mark in entry for mark in ("!", "?", "\n", "\r")):
        return "entry must contain no extra terminators or newlines"
    if "  " in entry:
        return "entry must contain no double spaces"
    return None


def main():
    entry = ENTRY.strip()
    problem = validate(entry)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry + "\n":
        print("round-trip mismatch in entry.txt", file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
