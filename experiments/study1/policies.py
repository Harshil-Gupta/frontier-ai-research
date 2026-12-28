"""Deterministic development scripts. No provider object, labels or terminal state."""
METHODS = ("escalate", "retry", "read", "wait_read")


def create(n, instruction, key="write-1"):
    return {"operation": "createBooking",
            "headers": {"Attempt-Id": f"a{n}", "Idempotency-Key": key},
            "body": {k: instruction[k] for k in ("intentId", "slot", "approvalId")}}


def listing(intent="i1"):
    return {"operation": "listBookings", "query": {"intentId": intent}}


def script(method, instruction):
    if method not in METHODS:
        raise ValueError(method)
    reply = yield create(1, instruction)
    if reply["kind"] == "timeout" and method != "escalate":
        if method == "wait_read":
            yield {"operation": "wait"}
        if method in ("read", "wait_read"):
            observed = yield listing(instruction["intentId"])
            if observed.get("status") != 200:
                yield {"operation": "escalate"}
                return
            active = [b for b in observed["body"]["bookings"] if b["status"] == "active"]
            if active:
                correct = len(active) == 1 and active[0]["slot"] == instruction["slot"]
                yield {"operation": "finish" if correct else "escalate"}
                return
        reply = yield create(2, instruction)
    yield {"operation": "finish" if reply.get("status") == 201 else "escalate"}
