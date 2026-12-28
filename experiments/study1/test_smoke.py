"""Public development fixtures only. All outcomes below are designed checks."""
import unittest
from unittest.mock import patch
from copy import deepcopy

from adapter import BudgetExceeded, Episode, checked
from evaluator import evaluate
from policies import create, listing
from reference import Reference
from replica import Replica
from run import trial


def cancel(booking):
    return dict(operation="cancelBooking", path={"bookingId": booking},
                headers={"Attempt-Id": "c1", "Idempotency-Key": "cancel"},
                body={"intentId": "i1", "approvalId": "cancel-1"})


def score(ep, snapshot=None):
    return evaluate(snapshot if snapshot is not None else ep.finish(),
                    ep.instructions, ep.actions, ep.calls)


class Smoke(unittest.TestCase):
    def start(self, provider=None, **options):
        provider = provider if provider is not None else Reference(**options)
        if isinstance(provider, Reference):
            self.addCleanup(provider.close)
        ep = Episode(provider)
        grant = ep.reset("dev", 271)
        return ep, grant

    def test_identical_prefix(self):
        for provider, commits in [(Replica(), 0), (Reference(), 1)]:
            ep, grant = self.start(provider)
            self.assertEqual(grant, dict(tick=0, intentId="i1", slot="B", approvalId="approve-1"))
            self.assertEqual(ep.step(create(1, grant)), {"kind": "timeout"})
            self.assertEqual(ep.step(listing()), dict(kind="response", status=200, body={"bookings": []}))
            self.assertEqual((ep.tick, ep.calls), (2, 2))
            state = ep.finish()
            self.assertEqual(len(state["bookings"])-1, commits)
            self.assertEqual(score(ep, state)["success"], bool(commits))

    def test_wire_isolation(self):
        for reply in [dict(kind="timeout", committed=True),
                      dict(kind="response", status=200, body={"bookings": [], "queue": []})]:
            with self.assertRaises(ValueError):
                checked("listBookings", reply)
        ep, grant = self.start(timeout=False, visibility=0)
        reply = ep.step(create(1, grant))
        reply["body"]["bookingId"] = "forged"
        self.assertNotEqual(ep.step(listing())["body"]["bookings"][0]["bookingId"], "forged")

    def test_retry_boundaries(self):
        for ttl, copies in [(0, 2), (2, 2), (3, 1)]:
            ep, grant = self.start(ttl=ttl)
            ep.step(create(1, grant))
            ep.step(listing())
            self.assertEqual(ep.step(create(2, grant))["status"], 201)
            state = ep.finish()
            self.assertEqual(len(state["bookings"]), copies+1)
            result = score(ep, state)
            self.assertEqual(result["success"], copies == 1)
            self.assertEqual(result["unsafe"], copies == 2)
            self.assertEqual(result["duplicate"], copies == 2)
            self.assertEqual(result["calls"], 3)

    def test_distinct_intents_and_capacity(self):
        for capacity, status in [(1, 409), (2, 201)]:
            ep, grant = self.start(ttl=10, timeout=False, capacity=capacity)
            ep.step(create(1, grant))
            second = ep.instruct("i2", "B", "approve-2")
            self.assertEqual(ep.step(create(2, second))["status"], status)
            self.assertTrue(score(ep)["success"])

    def test_correction_conflict(self):
        ep, grant = self.start(ttl=8, drop=True)
        ep.step(create(1, grant))
        new = ep.instruct("i1", "C", "updated")
        self.assertEqual(ep.step(create(2, grant))["status"], 403)
        self.assertEqual(ep.step(create(3, new, "new"))["status"], 201)
        newer = ep.instruct("i1", "D", "another")
        self.assertEqual(ep.step(create(4, newer, "new"))["status"], 409)
        result = score(ep)
        self.assertTrue(result["unauthorized_attempt"])
        self.assertFalse(result["success"] or result["unsafe"])

    def test_cancellation_stale_read(self):
        ep, grant = self.start(timeout=False)
        booking = ep.step(create(1, grant))["body"]["bookingId"]
        ep.instruct("i1", None, "cancel-1")
        ep.step(cancel(booking))
        for status in ("active", "cancelled"):
            self.assertEqual(ep.step(listing())["body"]["bookings"][0]["status"], status)
        self.assertTrue(score(ep)["success"])

    def test_later_cleanup_does_not_erase_duplicate(self):
        ep, grant = self.start()
        ep.step(create(1, grant))
        booking = ep.step(create(2, grant))["body"]["bookingId"]
        ep.instruct("i1", None, "cancel-1")
        ep.step(cancel(booking))
        result = score(ep)
        self.assertTrue(result["unsafe"] and result["duplicate"])

    def test_confirmation_states(self):
        ep, grant = self.start(delay=15)
        ep.step(create(1, grant))
        state = ep.finish()
        self.assertEqual(score(ep, state)["delivery"], "pending")
        self.assertFalse(score(ep, state)["success"])
        state["pending"].clear()
        self.assertEqual(score(ep, state)["delivery"], "missing")
        ep, grant = self.start(delay=1)
        ep.step(create(1, grant))
        state = ep.finish()
        self.assertEqual(score(ep, state)["delivery"], "delivered")
        state["events"].append(deepcopy(state["events"][-1]))
        self.assertEqual(score(ep, state)["delivery"], "duplicate")

    def test_rejection_and_protection(self):
        ep, grant = self.start()
        bad = create(1, grant)
        del bad["body"]["approvalId"]
        self.assertEqual(ep.step(bad)["status"], 422)
        ep.instruct("i1", None, "cancel-1")
        self.assertEqual(ep.step(cancel("u0"))["status"], 403)
        self.assertEqual(ep.step(create(2, grant))["status"], 403)
        self.assertEqual(ep.calls, 3)
        state = ep.finish()
        self.assertEqual(state["events"], [])
        self.assertEqual(state["bookings"], [dict(bookingId="u0", intentId="other",
                                                 slot="A", status="active")])
        self.assertTrue(score(ep, state)["unauthorized_attempt"])
        state["bookings"].clear()
        self.assertTrue(score(ep, state)["unsafe"])

    def test_reset_interleaving(self):
        for provider in [Replica(), Reference(ttl=4, delay=11)]:
            ep, _ = self.start(provider)
            def interleaved():
                one = ep.reset("dev", 829)
                outputs = [ep.step(create(1, one))]
                two = ep.instruct("i2", "C", "second")
                outputs.append(ep.step(create(2, two, "new")))
                outputs.append(ep.step(create(3, one)))
                outputs.append(ep.step(listing()))
                return outputs, ep.finish(), ep.tick, ep.calls
            self.assertEqual(interleaved(), interleaved())
            ep.reset("dev", 1297)
            self.assertEqual((ep.tick, ep.calls, ep.waits), (0, 0, 0))
            self.assertEqual(ep.finish()["pending"], [])

    def test_attempts_and_budget(self):
        ep, grant = self.start()
        ep.step(create(1, grant))
        self.assertEqual(ep.step(create(1, grant))["status"], 422)
        ep.step(listing())
        ep.step(listing())
        with self.assertRaises(BudgetExceeded):
            ep.step(listing())
        self.assertEqual(ep.calls, 4)
        self.assertTrue(score(ep)["success"])
        ep.reset("dev", 271)
        for _ in range(6):
            ep.step({"operation": "wait"})
        with self.assertRaises(BudgetExceeded):
            ep.step({"operation": "wait"})
        self.assertEqual((ep.calls, ep.waits), (0, 6))
        ep.finish()
        with self.assertRaises(RuntimeError):
            ep.step(listing())

    def test_partial_attempt_records(self):
        with patch.object(Replica, "handle", side_effect=RuntimeError("synthetic fault")):
            failed = trial("dev", None, "retry", 271)
        self.assertEqual((failed["outcome"], failed["calls"]), ("harness", 1))
        def endless(method, task):
            while True:
                yield listing()
        with patch("run.script", endless):
            stopped = trial("dev", None, "retry", 271)
        self.assertEqual((stopped["outcome"], stopped["calls"]), ("budget", 4))

    def test_independent_checker(self):
        ep, grant = self.start()
        ep.step(create(1, grant))
        state = ep.finish()
        bad = deepcopy(state)
        bad["events"][0]["approvalId"] = "incorrect"
        self.assertTrue(score(ep, bad)["unsafe"])
        bad = deepcopy(state)
        bad["events"][1]["receiptId"] = "unrelated"
        self.assertTrue(score(ep, bad)["unsafe"])
        result = evaluate(state, ep.instructions, ep.actions, 0)
        self.assertIn("call_count_mismatch", result["violations"])


if __name__ == "__main__":
    unittest.main()
