#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes a single known-issue patch note to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os
import sys


# The patch note itself: a known issue the planet still carries.
ISSUE = "Known issue"
SYMPTOM = "the Sun sets at 4pm in winter"
CAUSE = "Earth is tilted 23.4°"
RESOLUTION = "none planned — the tilt is load-bearing"

MAX_CHARS = 180


def compose_note() -> str:
    """Assemble the three changelog clauses into one line.

    Whitespace is collapsed to single spaces so the note can never
    accidentally span lines or carry double spaces, whatever the
    clause constants hold.
    """
    clauses = [
        f"{ISSUE}: {SYMPTOM}.",
        f"Root cause: {CAUSE}.",
        f"Fix: {RESOLUTION}.",
    ]
    joined = " ".join(clauses)
    return " ".join(joined.split())


def output_path() -> str:
    """Resolve the output file from the harness-provided directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    note = compose_note()
    if not note.strip():
        print("error: patch note is empty", file=sys.stderr)
        return 1
    if len(note) > MAX_CHARS:
        print(
            f"error: patch note is {len(note)} chars, over the "
            f"{MAX_CHARS}-char gate",
            file=sys.stderr,
        )
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(note)
    print(f"wrote {len(note)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
