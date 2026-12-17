#!/usr/bin/env python3
"""Unanimous, 1-0 -- an excuse with impeccable procedure.

The speaker does not deny eating the last Christmas cookie. Instead
they claim the decision was put to a family vote in the small hours,
when the rest of the household was asleep and could not object. The
result is reported with a straight face: a single vote in favour,
none against, carried unanimously. The comedy is the gap between
the solemn democratic process and the one person who staged it.
"""

import os
import sys

# The entry: one line, first person, the eater speaking.
LINE = (
    "I called a family vote on the last cookie at 2:47 a.m.; "
    "everyone asleep abstained, so it passed 1-0, unanimously."
)

# The gate from the kit: UTF-8 text of 1 to 120 characters.
LIMIT = 120


def gate_problems(text):
    """List every way `text` would fail the competition gate."""
    problems = []
    if not text.strip():
        problems.append("text is only white space")
    if len(text) > LIMIT:
        problems.append("text is over %d characters" % LIMIT)
    if "\n" in text or "\r" in text:
        problems.append("text is not a single line")
    if text != text.strip():
        problems.append("text has padding at an edge")
    lowered = text.lower()
    for marker in ("http://", "https://", "www."):
        if marker in lowered:
            problems.append("text carries a link")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("text is not encodable as UTF-8")
    return problems


def destination():
    """Where the harness reads the entry from."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def emit(path, text):
    """Write the line, then prove the bytes on disk match it."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise SystemExit("read-back mismatch at " + path)
    return path


def main(argv):
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print("gate: " + problem, file=sys.stderr)
        return 1
    if "--check" in argv:
        print("ok: %d of %d characters, one line, no links"
              % (len(LINE), LIMIT))
        print(LINE)
        return 0
    written = emit(destination(), LINE)
    print("wrote %s (%d characters)" % (written, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
