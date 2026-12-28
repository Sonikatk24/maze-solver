import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import *


class MainTest(unittest.TestCase):
    def test_basic(self):
        self.assertTrue(len(solve(["S.E"])) == 3)


if __name__ == "__main__":
    unittest.main()
