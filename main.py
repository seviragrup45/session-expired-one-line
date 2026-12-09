#!/usr/bin/env python3
"""Session-expired one-liner entry writer.

Builds the entry from its two halves (the stale-session notice and the
sting), checks it against the competition's hard limits, then writes it
to ``entry.txt`` inside the output directory.

The output is fully deterministic: no timestamps, no randomness, no
environment-dependent content, so repeated runs produce identical bytes.
"""

import os
import sys

# Hard limits from the bounty rules.
MAX_LENGTH = 199
MIN_LENGTH = 1

# The entry, assembled from a notice clause and a punchline clause.
_NOTICE = "Your session has expired. Please log in again"
_STING = "your unsaved work just waved goodbye from behind this screen."
_SEPARATOR = " \u2014 "


def build_entry() -> str:
    """Join the notice and the sting into the single entry line."""
    return _NOTICE + _SEPARATOR + _STING


def check_entry(entry: str) -> list[str]:
    """Return a list of validation problems; empty means the entry is fine."""
    problems: list[str] = []
    if len(entry) < MIN_LENGTH:
        problems.append("entry is empty")
    if entry != entry.strip() or not entry.strip():
        problems.append("entry is blank or has stray surrounding whitespace")
    if len(entry) > MAX_LENGTH:
        problems.append(
            f"entry is {len(entry)} characters, over the {MAX_LENGTH} limit"
        )
    if any(ch in entry for ch in ("\n", "\r")):
        problems.append("entry must fit on one line")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    return problems


def resolve_output_dir() -> str:
    """Honour OUTPUT_DIR when set, otherwise fall back to /output."""
    directory = os.environ.get("OUTPUT_DIR") or "/output"
    return directory


def main(argv: list[str] | None = None) -> int:
    entry = build_entry()
    problems = check_entry(entry)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
        handle.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
