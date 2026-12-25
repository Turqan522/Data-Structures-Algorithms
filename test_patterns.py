import unittest
from bisect import bisect_left
from random import Random
import patterns as p
import solutions as s


class Algorithms(unittest.TestCase):
    def test_against_exhaustive_search(self):
        rng = Random(52)
        for _ in range(300):
            a = [rng.randrange(-3, 4) for _ in range(rng.randrange(16))]
            k = rng.randrange(-5, 6)
            slices = [a[i:j] for i in range(len(a)) for j in range(i+1, len(a)+1)]
            self.assertEqual(p.count_subarrays(a, k), sum(sum(b) == k for b in slices))
            best = max((len(b) for b in slices if len(b) == len(set(b))), default=0)
            self.assertEqual(p.longest_unique(a), best)
            self.assertEqual(s.lower_bound(sorted(a), k), bisect_left(sorted(a), k))
            expected = [next((j-i for j in range(i+1, len(a)) if a[j] > t), 0)
                        for i, t in enumerate(a)]
            self.assertEqual(p.warmer_days(a), expected)

    def test_routes(self):
        graph = {'A': [('B', 9), ('C', 2)], 'C': [('B', 3)], 'B': [('A', 0)]}
        self.assertEqual(p.distances(graph, 'A'), {'A': 0, 'C': 2, 'B': 5})
        self.assertEqual(s.shortest_path({'A': ['B', 'C'], 'C': ['B']}, 'A', 'B'), ['A', 'B'])
        with self.assertRaises(ValueError):
            p.distances({'A': [('B', -1)]}, 'A')

    def test_dependencies(self):
        self.assertEqual(p.schedule({1: [2], 2: [3]}), [1, 2, 3])
        with self.assertRaises(ValueError):
            p.schedule({1: [2], 2: [1]})

    def test_components(self):
        uf = p.UnionFind(range(4))
        self.assertTrue(uf.union(0, 1))
        self.assertTrue(uf.union(2, 1))
        self.assertFalse(uf.union(2, 0))
        self.assertNotEqual(uf.root(1), uf.root(3))

    def test_boundaries(self):
        self.assertEqual(p.merge_intervals([(3, 6), (1, 3), (2, 4)]), [(1, 6)])
        self.assertEqual(p.min_coins([1, 3, 4], 6), 2)
        self.assertEqual(p.min_coins([2], 3), -1)
        self.assertEqual(p.min_coins([], 0), 0)
        self.assertEqual(s.two_sum([5, 5], 10), (0, 1))
        self.assertFalse(s.balanced('([)]'))
