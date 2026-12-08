#!/usr/bin/env python3
"""make.fun entry: One sentence that makes a stranger smile.

Reads the chosen sentence from entry.txt next to this file, validates the
gate (UTF-8, 1-280 chars, single sentence), and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import re
import sys


def load_entry() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def validate(line: str) -> None:
    """Gate checks: 1-280 chars, one sentence, no links, no wallet addresses."""
    assert line == line.strip(), "entry has surrounding whitespace"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    # Exactly one sentence: a single terminal mark at the end, none inside.
    terminators = sum(line.count(c) for c in ".!?")
    assert terminators == 1 and line[-1] in ".!?", (
        f"entry must be one sentence, found {terminators} terminators"
    )
    # No links.
    assert "http" not in line.lower() and "www." not in line.lower(), (
        "entry must contain no links"
    )
    # No wallet addresses: no long base58/hex-looking token.
    assert not re.search(r"\b[1-9A-HJ-NP-Za-km-z]{32,}\b", line), (
        "entry must contain no wallet addresses"
    )


def main() -> int:
    line = load_entry()
    validate(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify an exact round-trip.
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "round-trip mismatch"
    print(f"Wrote {path}: {len(line)} chars")
    print(f"Entry: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
