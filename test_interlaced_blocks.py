import unittest
from itertools import combinations, product
from functools import lru_cache
from random import Random

from interlaced_blocks import match


def oracle(a, b):
    @lru_cache(None)
    def visit(i, j):
        return max((1 + visit(v + 1, z + 1)
                    for u, v in combinations(range(i, len(a)), 2)
                    for w, z in combinations(range(j, len(b)), 2)
                    if min(a[v], b[z]) > max(a[u], b[w])), default=0)
    return visit(0, 0)


class Blocks(unittest.TestCase):
    def check_rows(self, a, b):
        out = match(iter(a), iter(b))
        self.assertEqual(len(out), oracle(a, b))
        last_a = last_b = -1
        for u, v, w, z in out:
            self.assertTrue(last_a < u < v < len(a))
            self.assertTrue(last_b < w < z < len(b))
            self.assertLess(max(a[u], b[w]), min(a[v], b[z]))
            last_a, last_b = v, z

    def test_touch(self):
        self.assertEqual(match([1, 3], [3, 7]), ())
        self.assertEqual(match([1, 3], [1, 3]), ((0, 1, 0, 1),))

    def test_long_integers(self):
        self.check_rows([-10**100, -1, 2, 3], [-10, 1, 2, 10**100])

    def test_all_small(self):
        rows = [s for k in range(7) for s in combinations(range(6), k)]
        for a, b in product(rows, repeat=2):
            self.check_rows(a, b)

    def test_seeded(self):
        rng = Random(5301)
        for _ in range(350):
            a, b = [sorted(rng.sample(range(-30, 40), rng.randrange(10)))
                    for _ in range(2)]
            self.check_rows(a, b)

    def test_errors(self):
        for row in [[1, 1], [2, 1]]:
            with self.assertRaises(ValueError):
                match([], row)
        for x in [True, 5.0, "3"]:
            with self.assertRaises(TypeError):
                match([x], [])


if __name__ == "__main__":
    unittest.main()
