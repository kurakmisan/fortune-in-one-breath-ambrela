"""Fortune in One Breath -- make.fun bounty entry (@ambrela).

Writes one line of fortune cookie wisdom to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR outside the grader).

The line: "One breath is all the future ever asks you to take at a time."
Gate: UTF-8 text, 1-80 characters including the trailing newline, not
only whitespace. Deterministic, stdlib-only, no network, no randomness,
no clock.
"""

import os
from pathlib import Path

LINE = "One breath is all the future ever asks you to take at a time."

TEXT = LINE + "\n"


def main() -> None:
    assert 1 <= len(TEXT) <= 80, f"entry must be 1-80 chars, got {len(TEXT)}"
    assert TEXT.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    # Read-back verify: the file on disk must match exactly what we meant.
    assert target.read_text(encoding="utf-8") == TEXT, "read-back mismatch"


if __name__ == "__main__":
    main()
