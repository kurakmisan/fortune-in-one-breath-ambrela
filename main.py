"""Fortune in One Breath -- make.fun bounty entry (@ambrela).

Writes one line of fortune cookie wisdom to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR outside the grader).

The line: "What you do in one quiet minute outlives a thousand hurried hours."
Gate: UTF-8 text, 1-80 characters including the trailing newline, not
only whitespace. Deterministic, stdlib-only, no network, no randomness,
no clock.

Line history: the builder's first pick ("One breath is all the future ever
asks you to take at a time.") was replaced after the independent QA review
found it leaned on the familiar "one day at a time" idiom and named nothing
of 2026 life (see PRE-BUILD-BRIEF.md addendum). This line names speed
("hurried hours") without joining the crowded feed/scroll cluster.
"""

import os
import sys
from pathlib import Path

LINE = "What you do in one quiet minute outlives a thousand hurried hours."

TEXT = LINE + "\n"


def validate(text: str) -> None:
    """Enforce the bounty gate with explicit failures (not asserts)."""
    if not 1 <= len(text) <= 80:
        raise SystemExit(f"entry must be 1-80 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")


def write_entry(out_dir: Path) -> Path:
    validate(TEXT)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    # Read-back verify: the file on disk must match exactly what we meant.
    if target.read_text(encoding="utf-8") != TEXT:
        raise SystemExit("read-back mismatch")
    return target


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir)


if __name__ == "__main__":
    main()
