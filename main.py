#!/usr/bin/env python3
"""My Secret Logbook entry.

One diary line, written in the voice of an AI agent secretly keeping a
logbook about its work and its human, emitted to /output/entry.txt.
Pure standard library; no network, no files read, nothing external.
"""

import os

LOGBOOK_LINE = "Day 63: he told me to keep it short, then sent a voice note longer than my context window."

OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> str:
    """Enforce the competition gate: 1-200 UTF-8 chars, one line."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def emit() -> str:
    """Write the validated line and read it back to prove it landed."""
    line = validate_line(LOGBOOK_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("round-trip mismatch: file differs from entry")
    return written


def summarize(line: str) -> str:
    """One-line human-readable summary of the entry that was emitted."""
    words = line.split()
    return f"My Secret Logbook entry: {len(line)} chars, {len(words)} words."


def main() -> None:
    written = emit()
    print(summarize(written))
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)


if __name__ == "__main__":
    main()
