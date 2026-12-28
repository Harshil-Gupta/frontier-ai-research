"""Checks with invented hypotheses only. No project owner labels."""
from fractions import Fraction as Q
from itertools import combinations
from unittest import TestCase, main
from method import ASK, TEST, SPACE, LETTERS, OPTIONS, METHODS, accepts, make_plan
from evaluate import label, measure, score, paired
from inputs import rule


class Controls(TestCase):
    def test_classes(self):
        self.assertEqual(len(ASK),12)
        self.assertEqual(len(TEST),29)
        self.assertFalse(set(TEST)&set(ASK))
        # Independently enumerate legal rule combinations.
        patterns=list(LETTERS)+[''.join(p) for p in combinations(LETTERS,2)]
        full={tuple(sorted(x)) for count in (1,2,3) for x in combinations(patterns,count)
              if any(len(p)==1 for p in x)
              and all(not set(a)<set(b) for a in x for b in x)}
        self.assertEqual(len(full),len(SPACE))
        self.assertSetEqual(full,set(SPACE))
        for h in SPACE:
            self.assertEqual([label(h,x) for x in ASK+TEST],[accepts(h,x) for x in ASK+TEST])
            self.assertTrue(0<sum(label(h,x) for x in TEST)<29)

    def test_errors(self):
        for value in (["A","AB"],["C","C"],["A","CB"],["AB"],["G"],[],["A","B","C","D"]):
            with self.assertRaises(ValueError):
                rule(value)

    def test_metrics(self):
        m=measure([1]*10+[0]*19,[1]*8+[0]*19+[1]*2)
        self.assertEqual(m,(Q(161,190),Q(2,19),Q(2,10),2,2))

    def test_counting(self):
        demo=[("A",),("B",),("A",),("C","DE")]
        for prior in (50,90):
            choices,preds=make_plan(demo,"D",prior)
            # Reconstruct the full prior explicitly with duplicate votes.
            weights={h:((100-prior)*len(demo)+prior*len(SPACE)*demo.count(h)) for h in SPACE}
            risks={}
            for question in OPTIONS:
                risk=0
                for answer in (0,1):
                    live={h:w for h,w in weights.items() if
                          (label(h,question) if question else 1)==answer}
                    if not live:
                        continue
                    total=sum(live.values())
                    for index,test in enumerate(TEST):
                        yes=sum(w for h,w in live.items() if label(h,test))
                        self.assertEqual(preds[question,answer][index],yes>total-yes)
                        risk+=min(yes,total-yes)
                if question:
                    risks[question]=risk
            self.assertEqual(set(choices["expected"]),{q for q in ASK if risks[q]==min(risks.values())})
            self.assertIn("A", choices["split"])
            self.assertTrue(all(len({label(h,q) for h in demo})==1 for q in choices["challenge"]))

    def test_fixed_budget(self):
        rows=[]
        perf,meta=score("demo","owner",0,[("B",),("C",)],"A",("A",),50,rows)
        self.assertEqual(sum(r["calls"] for r in rows),12)
        self.assertTrue(meta["absent"])
        for method in METHODS:
            if method!="none":
                self.assertGreaterEqual(perf["oracle"][0],perf[method][0])
            self.assertTrue(any(method in r["selectors"] for r in rows))

    def test_paired_interval(self):
        draws=[[0,0]]*250+[[1,1]]*9750
        both=paired([Q(-1,3),Q(1,3)],draws)
        self.assertFalse(both["low_positive"])
        self.assertEqual((both["wins"],both["ties"],both["losses"]),(1,0,1))


if __name__=="__main__":
    main()
