"""Unit tests for signal_grep.py's friction pattern on both How-it-went shapes."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from signal_grep import PATTERNS  # noqa: E402

FRICTION = PATTERNS["friction"]

HITS = [
    "- **Rating:** 6/10 · **Went well:** saved me time · **Went less well:** none",
    "- **Rating:** 5-6/10 · **Went well:** saved me time · **Went less well:** none",
    "- **Rating:** 1-4/10 · **Went well:** nothing stood out · **Went less well:** none",
    "- **Rating:** other · **Went well:** other · **Went less well:** none",
    "- **Rating:** 9-10/10 · **Went well:** saved me time · **Went less well:** too many questions",
    "- **Rating:** 8/10 · **Went well:** saved me time · **Went less well:** none, other",
    "- **Landed:** yes, fully · **Time:** about right · **Friction:** rework or wrong assumption",
    "- **Landed:** yes, fully · **Time:** about right · **Friction:** none, rework or wrong assumption",
    "- **Landed:** partly · **Time:** about right · **Friction:** none",
    "- **Landed:** yes, fully · **Time:** not worth it · **Friction:** none",
]

MISSES = [
    "- **Rating:** 10/10 · **Went well:** saved me time · **Went less well:** none",
    "- **Rating:** 9-10/10 · **Went well:** right first time · **Went less well:** none",
    "- **Rating:** 7-8/10 · **Went well:** nothing stood out · **Went less well:** none",
    "- **Rating:** 7/10 · **Went well:** saved me time · **Went less well:** none",
    "- **Landed:** yes, fully · **Time:** faster than doing it myself · **Friction:** none",
    "- **Landed:** mostly · **Time:** about right · **Friction:** none",
]


class FrictionPattern(unittest.TestCase):
    def test_hits(self):
        for line in HITS:
            with self.subTest(line=line):
                self.assertIsNotNone(FRICTION.search(line))

    def test_misses(self):
        for line in MISSES:
            with self.subTest(line=line):
                self.assertIsNone(FRICTION.search(line))


if __name__ == "__main__":
    unittest.main()
