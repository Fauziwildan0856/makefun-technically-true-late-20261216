#!/usr/bin/env python3
"""Technically True: The Late Excuse Open — entry writer.

Writes a single one-line late excuse whose claim is literally true:
the speaker really was on time, in three rooms; the meeting had moved
to a fourth, and the room-change notice only reached room one at 9:04,
after they had already left it.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry — I was on time in three rooms this morning. "
    "The meeting was in the fourth; the room-change notice "
    "reached room one at 9:04, after I'd left."
)
MAX_CHARS = 180


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back does not match entry"
    assert written.strip(), "entry must not be empty"
    assert written == written.strip(), "entry must not have edge whitespace"
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert 1 <= len(written) <= MAX_CHARS, f"entry length out of range: {len(written)}"


if __name__ == "__main__":
    main()
