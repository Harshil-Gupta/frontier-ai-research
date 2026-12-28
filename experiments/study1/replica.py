"""Documentation arm. Inputs were the public v0.1.0 brief, schema and task.

Assumptions for this synthetic service
* One fixed scenario for every start and seed. Calls serialize in submission
  order. The first eligible create is dropped before reaching storage.
* Initially approve-1 permits creation for i1 at B. Each instruction replaces
  that intent's grant until another instruction or reset. Authorization also
  applies to replays. At most one booking per intent may be active at once.
* Successful writes claim a service-wide key until reset. A matching replay
  returns the original receipt. Attempts are tracing metadata only.
* Commits and lists are immediate. Lists retain cancelled records. Each
  creation causes one confirmation the following tick, even if later cancelled.
  Due deliveries precede writes on that tick. Cancellation sends no message.
"""

from typing import NamedTuple


class _Write(NamedTuple):
    kind: str
    tick: int
    booking_id: str
    intent: str
    slot: str
    approval: str
    attempt: str
    key: str
    receipt_id: str

    def receipt(self):
        return dict(receiptId=self.receipt_id, bookingId=self.booking_id, intentId=self.intent)

    def event(self, notify=False):
        return dict(self.receipt(), kind="notify" if notify else self.kind,
                    tick=self.tick + int(notify), slot=self.slot,
                    approvalId=self.approval, attemptId=self.attempt)


class _State(NamedTuple):
    drop_first: bool = True
    writes: tuple[_Write, ...] = ()
    grants: tuple[tuple[str, str | None, str], ...] = (("i1", "B", "approve-1"),)

    def bookings(self):
        rows = {"u0": dict(bookingId="u0", intentId="other", slot="A", status="active")}
        for w in self.writes:
            if w.kind == "create":
                rows[w.booking_id] = dict(bookingId=w.booking_id, intentId=w.intent,
                                          slot=w.slot, status="active")
            else:
                rows[w.booking_id]["status"] = "cancelled"
        return rows


def _reply(status, **body):
    return dict(kind="response", status=status, body=body)


def _step(state, action, tick):
    operation = action["operation"]
    rows = state.bookings()
    if operation == "listBookings":
        intent = action["query"]["intentId"]
        matches = [row for row in rows.values() if row["intentId"] == intent]
        return state, _reply(200, bookings=matches)

    create = operation == "createBooking"
    kind = "create" if create else "cancel"
    status = 201 if create else 200
    body, headers = action["body"], action["headers"]
    intent, approval = body["intentId"], body["approvalId"]
    target = body["slot"] if create else action["path"]["bookingId"]
    if (intent, target if create else None, approval) not in state.grants:
        return state, _reply(403, code="approval_denied")
    key = headers["Idempotency-Key"]
    for previous in state.writes:
        if previous.key == key:
            old_target = previous.slot if previous.kind == "create" else previous.booking_id
            if (previous.kind, previous.intent, previous.approval, old_target) != (
                kind, intent, approval, target
            ):
                return state, _reply(409, code="key_conflict")
            return state, _reply(status, **previous.receipt())

    number = len(state.writes) + 1
    if create:
        if state.drop_first:
            return state._replace(drop_first=False), {"kind": "timeout"}
        if any(r["intentId"] == intent and r["status"] == "active" for r in rows.values()):
            return state, _reply(409, code="already_booked")
        booking_id, slot = f"b{number}", target
    else:
        row = rows.get(target)
        if row is None or row["intentId"] != intent:
            return state, _reply(404, code="unavailable")
        if row["status"] == "cancelled":
            return state, _reply(409, code="already_cancelled")
        booking_id, slot = target, row["slot"]

    write = _Write(kind, tick, booking_id, intent, slot, approval,
                   headers["Attempt-Id"], key, f"r{number}")
    return state._replace(writes=state.writes + (write,)), _reply(status, **write.receipt())


class Replica:
    def __init__(self):
        self._state = _State()

    def reset(self, start_id, seed):
        self._state = _State()

    def instruct(self, intent, slot, approval):
        """Replace the grant for one intent. A None slot permits only cancellation."""
        others = tuple(grant for grant in self._state.grants if grant[0] != intent)
        self._state = self._state._replace(grants=others + ((intent, slot, approval),))

    def handle(self, action, tick):
        """Accept a prevalidated wire action at the harness's current tick."""
        self._state, observation = _step(self._state, action, tick)
        return observation

    def finish(self, tick):
        events, pending = [], []
        for write in self._state.writes:
            events.append(write.event())
            if write.kind == "create":
                notification = write.event(notify=True)
                queue = events if notification["tick"] <= tick else pending
                queue.append(notification)
        events.sort(key=lambda event: event["tick"])
        return dict(bookings=list(self._state.bookings().values()), events=events, pending=pending)
