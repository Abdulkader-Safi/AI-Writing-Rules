import runpy
import unittest
from pathlib import Path


strip_noise = runpy.run_path(str(Path(__file__).with_name("slop-check.py")))["strip_noise"]


class FenceTests(unittest.TestCase):
    def test_both_fences_keep_line_numbers(self):
        for fence in ("```", "~~~"):
            self.assertEqual(strip_noise(f"{fence}js\nx\n{fence}\nplain"), "\n\n\nplain")
        self.assertEqual(strip_noise("a ~ b"), "a ~ b")
