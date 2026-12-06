#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt (or to the path given as the first argument).

The joke, in one sentence: a quantum computer is, physically, a
dilution refrigerator holding qubits a fraction of a degree above
absolute zero -- and the moment anyone measures it, its superposition
collapses. So it is, at once, the future of computing and a very
expensive fridge that only works when nobody is looking.

The program is fully deterministic: no randomness, no clock, no
network. Two runs produce byte-identical output, as the harness
requires.
"""

from __future__ import annotations

import os
import sys

# The entry: one line, at most 280 characters, no trailing newline.
LINE = (
    "I'm simultaneously the future of computing and a very expensive "
    "fridge that only works when nobody's looking."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Enforce the gate: 1-280 UTF-8 characters, not only whitespace."""
    if not line:
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def write_entry(path: str, line: str) -> None:
    """Write the line exactly, with no trailing newline, mode 0644."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


def main(argv: list[str]) -> int:
    if len(argv) > 1 and argv[1] in ("--check", "-c"):
        line = validate(LINE)
        print(f"entry OK: {len(line)} characters", file=sys.stderr)
        return 0
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    line = validate(LINE)
    write_entry(output_path, line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
