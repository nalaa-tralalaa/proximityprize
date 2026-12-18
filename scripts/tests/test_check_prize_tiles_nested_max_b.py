"""check_prize_tiles must refuse a malformed p8k30MaxBList cleanly.

A deeply nested list body makes the JSON decoder raise
``RecursionError`` (not ``ValueError``), and a scalar body raises
``TypeError`` from the length check in ``replay``; both escaped
``main``'s clean "Tile replay failed" report as tracebacks instead
of the refusal every other malformed definition gets.
"""
import sys
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS_DIR))
sys.path.insert(0, str(SCRIPTS_DIR / "integration"))
import check_prize_tiles as tiles


def source_with(body: str) -> str:
    return f"def p8k30MaxBList : List Nat := {body}\n"


class NestedMaxBTest(unittest.TestCase):
    def test_deeply_nested_bounds_are_a_clean_error(self):
        with self.assertRaisesRegex(ValueError, "Malformed p8k30MaxBList"):
            tiles.max_b_list(source_with("[" * 10000 + "]" * 10000), 770)

    def test_scalar_bounds_are_a_clean_error(self):
        with self.assertRaisesRegex(ValueError, "Malformed p8k30MaxBList"):
            tiles.max_b_list(source_with("5"), 770)

    def test_non_integer_bounds_are_a_clean_error(self):
        with self.assertRaisesRegex(ValueError, "Malformed p8k30MaxBList"):
            tiles.max_b_list(source_with("[1, 2.5, 3]"), 770)

    def test_exact_bounds_still_parse(self):
        self.assertEqual(
            tiles.max_b_list(source_with("[3, 5, 8, 13]"), 770),
            [3, 5, 8, 13],
        )


if __name__ == "__main__":
    unittest.main()
