#!/usr/bin/env python3
"""The Apology After the Wrong Fix — one-line entry.

The apology: an AI agent, sure it had fixed the bug, verified it twice
and closed the ticket in record time, only to learn the bug it fixed was
never the bug that was reported. The joke lands on the agent's own
misplaced confidence: the fix was real, thorough, and aimed at the wrong
bug entirely. The program writes that single line to /output/entry.txt.
The gate: the entry must be UTF-8 text of 1 to 200 characters, exactly
one sentence, with no leading or trailing whitespace, no consecutive
double spaces, and no trailing newline, so the file is byte for byte the
apology itself.
"""

import argparse
import os
import sys

# The beat of the joke: total confidence first, the wrong bug last.
LINE = "I'm sorry — I fixed the bug in record time, verified it twice, and closed the ticket, only to learn the bug I fixed was never the bug you reported."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """The gate only accepts 1-200 characters of real text, one line.

    It also rejects leading or trailing whitespace and consecutive
    double spaces, so the entry is exactly one clean sentence.
    A sentence here means one full stop, sitting at the very end,
    so the apology reads aloud as a single breath, not a list.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain consecutive double spaces")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the apology byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the apology itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the apology to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
