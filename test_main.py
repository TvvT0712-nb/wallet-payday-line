"""Gate tests for the wallet-payday one-liner entry.

Run: python3 -m unittest test_main -v
"""
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class GateTests(unittest.TestCase):
    def test_pool_has_at_least_twelve_candidates(self):
        self.assertGreaterEqual(len(main.POOL), 12)

    def test_every_candidate_passes_the_gate(self):
        for line in main.POOL:
            with self.subTest(line=line):
                # Kit gate: UTF-8 text of 1 to 200 characters, not only
                # white space. We also hold ourselves to one line.
                self.assertTrue(1 <= len(line) <= 200)
                self.assertTrue(line.strip())
                self.assertNotIn("\n", line)
                self.assertNotIn("\r", line)
                line.encode("utf-8")  # must be UTF-8 encodable

    def test_winner_is_in_pool_and_in_sweet_spot(self):
        winner = main.choose_line()
        self.assertIn(winner, main.POOL)
        self.assertTrue(100 <= len(winner) <= 199)

    def test_choice_is_deterministic(self):
        self.assertEqual(main.choose_line(), main.choose_line())
        scores = [main.score_line(line) for line in main.POOL]
        self.assertEqual(scores, [main.score_line(line) for line in main.POOL])

    def test_stock_gags_are_penalised(self):
        stock = "I am broke again because rent and noodles and a latte ate my paycheck yesterday."
        specific = (
            "Yesterday I held your whole paycheck; by 9:04 a.m. the $86 "
            "parking ticket you called future-me's problem had emptied me."
        )
        self.assertLess(main.score_line(stock), main.score_line(specific))

    def test_write_entry_writes_exact_line_as_utf8(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            written = main.write_entry(target)
            self.assertEqual(written, target)
            data = target.read_bytes()
            text = data.decode("utf-8")
            self.assertEqual(text, main.choose_line())
            self.assertTrue(1 <= len(text) <= 200)
            self.assertNotIn("\n", text)

    def test_makefun_output_dir_env_wins(self):
        with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": "/tmp/x-out"}):
            self.assertEqual(main.default_output_path(),
                             Path("/tmp/x-out/entry.txt"))

    def test_default_output_prefers_slash_output_when_present(self):
        # In the grader sandbox /output exists; locally it may not, in
        # which case we fall back to ./output/entry.txt.
        with mock.patch.dict(os.environ, {}, clear=True):
            path = main.default_output_path()
        if Path("/output").is_dir():
            self.assertEqual(path, Path("/output/entry.txt"))
        else:
            self.assertEqual(path, Path("output/entry.txt"))


if __name__ == "__main__":
    unittest.main()
