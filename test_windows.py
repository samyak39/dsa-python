from collections import Counter
from itertools import product
import unittest
from windows import longest_at_most, minimum_cover


class WindowTests(unittest.TestCase):
    def test_oracle(self):
        for size in range(8):
            for word in product("abc", repeat=size):
                spans = [(i, j) for i in range(size+1) for j in range(i, size+1)]
                hist = {p: Counter(word[slice(*p)]) for p in spans}
                for k in range(4):
                    matches = [p for p in spans if len(hist[p]) <= k]
                    best = max(matches, key=lambda p: p[1] - p[0])
                    self.assertEqual(longest_at_most(word, k), best)
                for target in ("", "ab", "aab", "cba"):
                    need = Counter(target)
                    valid = [p for p in spans if need <= hist[p]]
                    best = min(valid, key=lambda p: p[1] - p[0], default=None)
                    self.assertEqual(minimum_cover(word, target), best)

    def test_negative(self):
        with self.assertRaises(ValueError):
            longest_at_most([1], -1)

    def test_unicode(self):
        self.assertEqual(minimum_cover("△▲◇▲", "▲▲"), (1,4))
