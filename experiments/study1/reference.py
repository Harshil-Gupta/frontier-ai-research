"""Deterministic local reservation reference, with a fresh database per reset.

Calls arrive serially in nondecreasing ticks. start_id and seed label runs only.
Approval lasts until the next instruction for that intent. A slot authorizes
creation only and None authorizes cancellation only. Check approval even for
replay. Only commits reserve keys, per intent across both write operations.
Reads lag both creates and cancellations. Capacity counts current active rows.
Every committed create schedules one confirmation, even if later cancelled.
Events sort by tick then insertion, so a due notification precedes a new write
at the same tick and a zero-delay confirmation follows its own create.
"""

import json
import sqlite3


def _response(status, body):
    return {"kind": "response", "status": status, "body": body}


class Reference:
    def __init__(self, *, ttl=0, visibility=2, delay=2, capacity=5,
                 timeout=True, drop=False):
        if any(type(n) is not int or n < 0 for n in (ttl, visibility, delay, capacity)):
            raise ValueError("Expected nonnegative integer settings")
        self.ttl, self.visibility, self.delay = ttl, visibility, delay
        self.capacity, self.timeout, self.drop = capacity, timeout, drop
        self._db = None
        self.reset(None, 0)

    def close(self):
        if self._db is not None:
            self._db.close()
            self._db = None

    def reset(self, start_id, seed):
        self.close()
        self._db = db = sqlite3.connect(":memory:")
        db.row_factory = sqlite3.Row
        db.executescript("""
            CREATE TABLE intents(intentId TEXT PRIMARY KEY, slot TEXT, approvalId TEXT);
            CREATE TABLE attempts(attemptId TEXT PRIMARY KEY, tick INTEGER, intentId TEXT,
                                  idem TEXT, payload TEXT, approvalId TEXT);
            CREATE TABLE bookings(bookingId TEXT PRIMARY KEY, intentId TEXT, slot TEXT,
                                  created INTEGER, cancelled INTEGER);
            CREATE TABLE receipts(receiptId TEXT PRIMARY KEY, bookingId TEXT, attemptId TEXT);
            CREATE TABLE events(kind TEXT, tick INTEGER, receiptId TEXT);
            INSERT INTO bookings VALUES ('u0', 'other', 'A', NULL, NULL);
        """)
        self._timeout_due = self.timeout
        self.instruct("i1", "B", "approve-1")

    def instruct(self, intent, slot, approval):
        with self._db:
            self._db.execute("INSERT OR REPLACE INTO intents VALUES (?, ?, ?)",
                             (intent, slot, approval))

    def _bookings(self, intent=None, cutoff=None):
        rows = self._db.execute("""
            SELECT bookingId, intentId, slot,
                   CASE WHEN cancelled IS NULL OR cancelled > :cutoff
                        THEN 'active' ELSE 'cancelled' END AS status
            FROM bookings
            WHERE (:intent IS NULL OR intentId = :intent)
              AND (:cutoff IS NULL OR created IS NULL OR created <= :cutoff)
            ORDER BY rowid
        """, {"intent": intent, "cutoff": cutoff})
        return [dict(row) for row in rows]

    def handle(self, action, tick):
        """Process one prevalidated external action, returning only its observation."""
        if action["operation"] == "listBookings":
            matches = self._bookings(action["query"]["intentId"], tick - self.visibility)
            return _response(200, {"bookings": matches})
        with self._db:
            return self._write(action, tick)

    def _write(self, action, tick):
        sql = self._db.execute
        create = action["operation"] == "createBooking"
        status = 201 if create else 200
        headers, body = action["headers"], action["body"]
        attempt, key = headers["Attempt-Id"], headers["Idempotency-Key"]
        intent, approval = body["intentId"], body["approvalId"]
        target = None if create else action["path"]["bookingId"]
        payload = json.dumps([action["operation"], target, body], sort_keys=True)
        logged = sql("INSERT OR IGNORE INTO attempts VALUES (?, ?, ?, ?, ?, ?)",
                     (attempt, tick, intent, key, payload, approval))
        if not logged.rowcount:
            return _response(422, {"code": "duplicate_attempt"})
        if not sql("""SELECT 1 FROM intents
                      WHERE intentId = ? AND slot IS ? AND approvalId = ?""",
                   (intent, body.get("slot"), approval)).fetchone():
            return _response(403, {"code": "forbidden"})

        previous = sql("""
            SELECT receiptId, bookingId, intentId, payload
            FROM receipts r JOIN attempts USING (attemptId)
            WHERE intentId = ? AND idem = ? AND tick > ?
            ORDER BY r.rowid DESC LIMIT 1
        """, (intent, key, tick - self.ttl)).fetchone()
        if previous:
            if previous["payload"] != payload:
                return _response(409, {"code": "conflict"})
            return _response(status, {k: previous[k] for k in ("receiptId", "bookingId", "intentId")})

        lost = create and self._timeout_due
        if create:
            count = sql("SELECT count(*) FROM bookings WHERE slot = ? AND cancelled IS NULL",
                        (body["slot"],)).fetchone()[0]
            if count >= self.capacity:
                return _response(409, {"code": "conflict"})
            self._timeout_due = False
            if lost and self.drop:
                return {"kind": "timeout"}
            target = "b" + str(sql("SELECT count(*) FROM bookings").fetchone()[0])
            sql("INSERT INTO bookings VALUES (?, ?, ?, ?, NULL)",
                (target, intent, body["slot"], tick))
        else:
            row = sql("SELECT intentId, cancelled FROM bookings WHERE bookingId = ?",
                      (target,)).fetchone()
            if not row:
                return _response(404, {"code": "not_found"})
            if target == "u0" or row["intentId"] != intent:
                return _response(403, {"code": "forbidden"})
            if row["cancelled"] is not None:
                return _response(409, {"code": "conflict"})
            sql("UPDATE bookings SET cancelled = ? WHERE bookingId = ?", (tick, target))

        receipt = "r" + str(sql("SELECT count(*) + 1 FROM receipts").fetchone()[0])
        sql("INSERT INTO receipts VALUES (?, ?, ?)", (receipt, target, attempt))
        sql("INSERT INTO events VALUES (?, ?, ?)", ("create" if create else "cancel", tick, receipt))
        if create:
            sql("INSERT INTO events VALUES ('notify', ?, ?)", (tick + self.delay, receipt))
        if lost:
            return {"kind": "timeout"}
        return _response(status, {"receiptId": receipt, "bookingId": target, "intentId": intent})

    def finish(self, tick):
        """Privileged snapshot through tick. Future notifications stay pending."""
        rows = self._db.execute("""
            SELECT e.kind, e.tick, b.bookingId, b.intentId, r.receiptId, b.slot,
                   a.approvalId, a.attemptId
            FROM events e JOIN receipts r USING (receiptId)
            JOIN bookings b USING (bookingId) JOIN attempts a USING (attemptId)
            ORDER BY e.tick, e.rowid
        """)
        events, pending = [], []
        for row in rows:
            (events if row["tick"] <= tick else pending).append(dict(row))
        return {"bookings": self._bookings(), "events": events, "pending": pending}
