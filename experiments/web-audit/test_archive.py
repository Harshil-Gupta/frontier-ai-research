import json
import unittest

from analysis import bounds, complete, errors, exact_sign, group_tasks, holm, judge_change, paired, tallies, triage
from collect import normalize, reduce_record


def row(agent, task, auto, label, **kw):
    return dict(agent=agent, task=task, auto=auto, labels=[label], split="test", steps=3,
                error=False, truncated=False, **kw)


class ArchiveTests(unittest.TestCase):
    def test_mapping_and_threshold(self):
        self.assertEqual(normalize("v.resized.7"), "v.7")
        self.assertEqual(normalize("a.improved.validation.1"), "a.validation.1")
        info = dict(benchmark="v", model="m", annotation_task="v.resized.7", group="v",
                    task="opaque", agent="m", split="test", labels=[0], path="x")
        meta = dict(summary_info=dict(cum_reward=.5, n_steps=2), valid=True, seed=0,
                    trajectory_dir="m_on_v.resized.7_1")
        data = dict(agent="m", benchmark="v", judge="functional", trajectory_info=meta, goal="x")
        self.assertEqual(reduce_record(info, json.dumps(data).encode())["auto"], 0)
        meta["summary_info"]["cum_reward"] = .51
        reduced = reduce_record(info, json.dumps(data).encode())
        self.assertEqual(reduced["auto"], 1)
        self.assertNotEqual(reduced["goal"], "x")
        data["agent"] = "unrelated"
        with self.assertRaises(ValueError):
            reduce_record(info, json.dumps(data).encode())

    def test_preserve_matching(self):
        rows = [row("a", "1", 1, 0), row("b", "1", 0, 1),
                row("a", "2", 0, None), row("b", "2", 1, 1), row("b", "3", 1, 0)]
        tasks = group_tasks(rows)
        agents = ["a", "b"]
        self.assertEqual([complete(t, agents) for t in tasks], [True, False, False])
        self.assertEqual(bounds(tasks, agents)["human"]["ranges"], {"a": [0, 2], "b": [2, 2]})
        self.assertEqual(bounds(tasks, agents)["human"]["secure"], [])
        self.assertEqual(tallies(tasks[:1], agents)["result"], "change")
        self.assertEqual(tallies([], agents), {"n": 0})
        with self.assertRaises(ValueError):
            group_tasks(rows + rows[:1])

    def test_ties_and_reversal(self):
        agents = ["a", "b"]
        tasks = group_tasks([row("a", str(i), 1, 0) for i in range(12)] +
                            [row("b", str(i), 0, 1) for i in range(12)])
        result = tallies(tasks, agents)
        pairs = paired(tasks, agents)
        self.assertEqual(pairs[0]["strict_after_one_removed"], 12)
        self.assertEqual(pairs[0]["shift"]["ci95_counts"], [-24, -24])
        holm([pairs[0]["auto"], pairs[0]["human"]])
        group = dict(primary=result, bounds=bounds(tasks, agents), pairs=pairs,
                     sensitivity={"same_goal": result})
        self.assertEqual(judge_change(group), "supported")
        group["bounds"]["auto"]["secure"] = []
        self.assertEqual(judge_change(group), "fragile")
        for task in tasks:
            task["a"]["auto"] = 0
        self.assertEqual(tallies(tasks, agents)["result"], "tie")

    def test_sign_holm(self):
        self.assertEqual(exact_sign(0, 0), 1)
        self.assertEqual(exact_sign(6, 0), 2/64)
        tests = [dict(p=x) for x in [.02, .001, .021]]
        holm(tests)
        self.assertEqual([t["holm"] for t in tests], [.04, .003, .04])

    def test_review_budget(self):
        rows = [row("a", str(i), int(i > 0), int(i != 1)) for i in range(6)]
        rows[1]["error"] = True
        self.assertEqual(errors(rows), dict(n=6, auto_only=1, human_only=1))
        for sample in triage(rows)["per_seed"]:
            self.assertEqual(sample["flags"]["n"], 2)
            self.assertEqual(sample["flags"]["auto_only"], 1)
            self.assertEqual(sample["failures"]["human_only"], 1)


if __name__ == "__main__":
    unittest.main()
