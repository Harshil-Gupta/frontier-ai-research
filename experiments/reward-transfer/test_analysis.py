"""Public and invented controls. These do not require access to the cache."""
from fractions import Fraction as Q
import itertools
import unittest
from random import Random
from analysis import chosen, draws, resample, tipping
from collect import repository


class Controls(unittest.TestCase):
    def test_repo(self):
        self.assertEqual(repository("v400","made-up__ice-cube-431"), "made-up__ice-cube")
        for suffix in ("", "-vX4"):
            self.assertEqual(repository("pro","instance_O__r-x-" + "9"*40 + suffix), "o__r-x")
        for bad in ("x-y-22", "instance_o__r-abc", "instance_o-r-"+"a"*40):
            with self.assertRaises(ValueError):
                repository("pro",bad)

    def test_choice(self):
        self.assertEqual(chosen({20:{1:1, 2:3}, 10:{1:2, 2:2}, 30:{1:1, 2:0}}),20)

    def test_tie_and_unattainable(self):
        f = [Q(1,2)]*2
        self.assertEqual(tipping(f, [1,-1]),0)
        self.assertIsNone(tipping(f, [1,2]))
        self.assertIsNone(tipping(f, [-1,-2]))
        self.assertEqual(tipping(f, [0,2]),Q(1,2))

    def test_redistribution(self):
        # Compare with the independent minimum over the intersection vertices
        # of the tie line, simplex and absolute-value breakpoints in 3 dimensions.
        for values in itertools.product(range(-2,3), repeat=3):
            weights = [Q(1,6),Q(2,6),Q(3,6)]
            candidates = []
            if not sum(w*v for w,v in zip(weights,values)):
                candidates.append(Q(0))
            for i,j,k in itertools.permutations(range(3)):
                if values[j]==values[k]:
                    continue
                for fixed in (Q(0),weights[i]):
                    second = (-fixed*values[i]-(1-fixed)*values[k])/(values[j]-values[k])
                    third = 1-fixed-second
                    if min(second,third)>=0:
                        candidates.append((abs(fixed-weights[i])+abs(second-weights[j])+abs(third-weights[k]))/2)
            self.assertEqual(tipping(weights,list(values)), min(candidates,default=None))

    def test_cluster_sampling(self):
        matrices = [(4,4,0,-1),(8,1,1,-2)]
        fixed = [([0,1],[2,2,2])]*100
        values = resample(matrices,fixed)
        self.assertEqual(values["repositories"],[8.333333]*2)
        self.assertEqual(values["repositories_and_seeds"],[-25.0]*2)
        self.assertEqual(draws(Random(271),2,8),draws(Random(271),2,8))

    def test_unequal_clusters(self):
        clusters = [(1,1,1,1), (9,-1,-1,-1)]
        samples = [([0,0],[0,1,2])]*2 + [([0,1],[0,1,2])]*96 + [([1,1],[0,1,2])]*2
        self.assertEqual(resample(clusters,samples)["repositories"],[0.0,0.0])


if __name__ == "__main__":
    unittest.main()
