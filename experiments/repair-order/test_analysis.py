import unittest
from itertools import permutations
from fractions import Fraction as F

from analysis import random_control, paired, orders, outcome, select


class Controls(unittest.TestCase):
    def setUp(self):
        self.rows = [[1,2,"a",.4,.5,0],[2,1,"b",.4,.6,1],[3,3,"b",.3,.3,1]]

    def test_ordering(self):
        features = [r[:-1] for r in self.rows]
        self.assertEqual(orders(features,"confidence"),[0,1,2])
        self.assertEqual(orders(features,"types:b,b"),[1,2,0])
        self.assertEqual(orders(features,"types:missing,b"),[1,0,2])
        self.assertEqual(orders(features,"learned"),[1,0,2])

    def test_stop(self):
        self.assertEqual(outcome(self.rows,"generator",1),(0,1))
        self.assertEqual(outcome(self.rows,"generator",2),(1,2))
        self.assertEqual(outcome(self.rows,"learned",2),(1,1))
        self.assertEqual(outcome(self.rows[:1],"generator",2),(0,1))

    def test_unseen(self):
        self.assertEqual(outcome(self.rows,"types:unseen",2),outcome(self.rows,"generator",2))

    def test_chooser(self):
        record = select({"a":self.rows})
        self.assertEqual((record["hits"],record["steps"],record["policy"]),(1,1,"types:b"))

    def test_exact_uniform(self):
        for n in range(1,6):
            for k in range(n+1):
                for cap in (1,2):
                    results = []
                    for order in permutations(range(n)):
                        hit = next((i for i,r in enumerate(order[:cap],1) if r<k),None)
                        results.append((int(hit is not None),hit or min(n,cap)))
                    self.assertEqual(random_control(n,k,cap),
                                     tuple(F(sum(col),len(results)) for col in zip(*results)))

    def test_pairing(self):
        self.assertEqual(paired([0]*2)["exact_p"],1)
        self.assertEqual(paired([1,1,1])["exact_p"],.25)
        self.assertEqual(paired([-1]*3)["low_pp"],-100)


if __name__ == "__main__":
    unittest.main()
