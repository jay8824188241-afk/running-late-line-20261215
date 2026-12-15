#!/usr/bin/env python3
"""Emit a one-line excuse for running late.

The program is deliberately deterministic: it checks the line against the
contest gate (a single non-empty line of at most 200 characters) and then
writes exactly those bytes, plus a trailing newline, every time it runs.
"""

import os
import sys

TITLE = "The Parrot Snooze Button"
LINE = (
    "Sorry I'm late: my neighbor's parrot learned my alarm sound, "
    "then spent the morning hitting snooze on me for sport."
)
MAX_CHARS = 200


def gate_problems(text):
    """Return a list of gate violations; empty means the line may ship."""
    problems = []
    if not text.strip():
        problems.append("line is blank")
    if "\n" in text or "\r" in text:
        problems.append("line spans more than one line")
    if len(text) > MAX_CHARS:
        problems.append(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    return problems


def destination(argv):
    """Optional first argument overrides /output/entry.txt (for testing)."""
    if len(argv) > 1:
        return argv[1]
    return os.path.join(os.sep, "output", "entry.txt")


def main(argv=None):
    argv = sys.argv if argv is None else argv
    problems = gate_problems(LINE)
    if problems:
        raise SystemExit("gate check failed: " + "; ".join(problems))
    target = destination(argv)
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"{TITLE}: wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
