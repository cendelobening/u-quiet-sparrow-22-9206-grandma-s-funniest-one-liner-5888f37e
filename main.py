#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

One line, at most 120 characters: the text a grandma sends the
moment she joins the family group chat -- she introduces herself,
asks about the stranger everyone keeps mentioning, and has
already cooked for him.
"""

import os
import sys

MAX_CHARS = 120

# Tightened beats: every clause earns its place, soup lands last
# before the formal sign-off grandmas always add to a text.
BEATS = (
    "HI DEAR, IT'S GRANDMA.",
    "I'M IN THE FAMILY CHAT.",
    "WHO IS LOL?",
    "IS HE COMING SUNDAY?",
    "I MADE EXTRA SOUP.",
    "LOVE, GRANDMA",
)

LINE = " ".join(BEATS)


def validate(line):
    """Enforce the gate: one UTF-8 line of 1..120 characters."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    n = len(line)
    if n > MAX_CHARS:
        raise ValueError(f"entry is {n} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # must be encodable as UTF-8
    return n


def resolve_output_path():
    """OUTPUT_DIR if set, else /output, else ./output fallback."""
    env_dir = os.environ.get("OUTPUT_DIR", "").strip()
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def write_entry(line, path):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    validate(LINE)
    write_entry(LINE, resolve_output_path())
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
