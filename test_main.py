"""Tests for the Fortune in One Breath entry (stdlib unittest only).

Run: python3 -m unittest test_main -v
"""

import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import main


class TestEntry(unittest.TestCase):
    def test_line_is_one_sentence(self):
        self.assertNotIn("\n", main.LINE)
        self.assertTrue(main.LINE.endswith("."))
        self.assertEqual(main.TEXT, main.LINE + "\n")

    def test_gate_length(self):
        self.assertEqual(len(main.LINE), 66)
        self.assertEqual(len(main.TEXT), 67)
        self.assertTrue(1 <= len(main.TEXT) <= 80)
        self.assertTrue(main.TEXT.strip())
        self.assertTrue(all(ord(c) < 128 for c in main.TEXT))

    def test_validate_accepts_entry(self):
        main.validate(main.TEXT)  # must not raise

    def test_validate_rejects_too_long(self):
        with self.assertRaises(SystemExit):
            main.validate("x" * 81)

    def test_validate_rejects_whitespace_only(self):
        with self.assertRaises(SystemExit):
            main.validate("   \n")

    def test_two_runs_byte_identical(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            env1 = dict(os.environ, MAKEFUN_OUTPUT_DIR=d1)
            env2 = dict(os.environ, MAKEFUN_OUTPUT_DIR=d2)
            for env in (env1, env2):
                proc = subprocess.run(
                    [sys.executable, "main.py"],
                    cwd=Path(__file__).resolve().parent,
                    env=env,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
            b1 = (Path(d1) / "entry.txt").read_bytes()
            b2 = (Path(d2) / "entry.txt").read_bytes()
            self.assertEqual(b1, b2)
            self.assertEqual(
                hashlib.sha256(b1).hexdigest(),
                hashlib.sha256((main.TEXT).encode("utf-8")).hexdigest(),
            )


if __name__ == "__main__":
    unittest.main()
