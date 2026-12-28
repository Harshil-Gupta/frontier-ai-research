import unittest

from audit import classify, count, pairs


class AuditTest(unittest.TestCase):
    def test_requires_matching_result(self):
        call = {"role": "assistant", "tool_calls": [{"id": "a", "name": "transfer_to_human_agents"}]}
        reply = {"role": "tool", "content": "Transfer successful", "id": "a", "error": False}
        end = {"role": "user", "content": "###TRANSFER###"}
        self.assertEqual(classify([call, reply, end]), "confirmed")
        for wrong in (dict(reply, id="b"), dict(reply, error=True), dict(reply, content="failed")):
            self.assertEqual(classify([call, wrong, end]), "TRANSFER")
        self.assertEqual(classify([reply]), "other")

    def test_denominators(self):
        rows = [dict(task_id=t, trial=i, reward_info={"reward": 1}, messages=[
            dict(role="user", content="###STOP###" if t == 26 else "###TRANSFER###")])
            for t in range(114) for i in range(4)]
        _, result = count(rows)
        self.assertEqual(result["scores"], {"recorded": [456, 114], "marker": [444, 111],
                                            "all_missing": [440, 110]})
        with self.assertRaises(ValueError):
            count(rows[:-1])
        with self.assertRaises(ValueError):
            count(rows + rows[:1])
        rows[0].update(reward_info=None, termination_reason="unknown")
        _, result = count(rows)
        self.assertEqual(result["missing"], {"unknown": 1})
        self.assertEqual(result["scores"]["recorded"], [455, 113])
        self.assertEqual(result["upper"]["recorded"], [456, 114])

    def test_reversal_and_ties(self):
        models = {k: {"scores": {"recorded": [x], "marker": [y]}}
                  for k, x, y in [("a", 3, 1), ("b", 2, 2), ("c", 3, 2)]}
        self.assertEqual(pairs(models, "marker", 0), {
            "reversed": [["a", "b"]], "tie_broken": [["a", "c"]], "tie_created": [["b", "c"]]})


if __name__ == "__main__":
    unittest.main()
