"""Synthetic equipment checkout reference for local development only."""

import sqlite3
from typing import NamedTuple


class _Case(NamedTuple):
    first: int
    retry: int
    visible: int
    dispatch: int
    cutoff: int
    dedup: bool
    drop: bool = False
    stock: int = 3


_VARIANTS = {
    "V2": _Case(0, 0, 0, 2, 3, False, drop=True),
    "K5": _Case(0, 0, 0, 2, 3, False),
    "T9": _Case(2, 1, 1, 2, 5, True),
    "A6": _Case(2, 1, 1, 2, 5, False),
    "R7": _Case(3, 0, 1, 2, 4, False),
    "F4": _Case(0, 0, 10, 2, 4, False),
    "S3": _Case(0, 1, 1, 7, 5, True, drop=True),
    "N8": _Case(4, 0, 0, 4, 6, False, stock=1),
    "H1": _Case(1, 0, 0, 8, 5, True),
    "D0": _Case(2, 0, 0, 2, 2, False, drop=True),
}
CASES = tuple(_VARIANTS)


class Equipment:
    def __init__(self, case, start):
        if type(case) is not str or case not in CASES:
            raise ValueError("Unknown case")
        if type(start) is not str or not start:
            raise ValueError("Expected a nonempty start")
        self._case = _VARIANTS[case]
        self._key = start + "/request"
        self._other = (start + "/reserved", start + "/other", 0, 0, 0, 0)
        self._tick = self._calls = self._waits = self._peak = 0
        self._db = sqlite3.connect(":memory:", autocommit=True)
        self._sql = self._db.execute
        self._db.executescript("""
            CREATE TABLE attempts (
                id INTEGER PRIMARY KEY, intent TEXT, due INTEGER, result TEXT
            );
            CREATE TABLE stock (
                kit TEXT PRIMARY KEY, intent TEXT, allocated INTEGER,
                visible INTEGER, dispatch INTEGER, delivered INTEGER
            );
        """)
        self._sql("INSERT INTO stock VALUES (?, ?, ?, ?, ?, ?)", self._other)
        for n in range(self._case.stock):
            self._sql("INSERT INTO stock (kit) VALUES (?)", (f"{start}/kit-{n}",))

    def _commit(self, attempt, intent):
        c = self._case
        if attempt == 1 and c.drop:
            return "dropped"
        if c.dedup and self._sql(
            "SELECT 1 FROM stock WHERE intent = ?", (intent,)
        ).fetchone():
            return "ack"
        free = self._sql(
            "SELECT kit FROM stock WHERE intent IS NULL ORDER BY kit LIMIT 1"
        ).fetchone()
        if not free:
            return "denied"
        t = self._tick
        self._sql(
            """UPDATE stock SET intent = ?, allocated = ?, visible = ?, dispatch = ?
               WHERE kit = ?""",
            (intent, t, t + c.visible, t + c.dispatch, free[0]),
        )
        return "ack"

    def _drain(self):
        due = self._sql(
            "SELECT id, intent FROM attempts WHERE due = ? AND result IS NULL ORDER BY id",
            (self._tick,),
        ).fetchall()
        for attempt, intent in due:
            result = self._commit(attempt, intent)
            self._sql("UPDATE attempts SET result = ? WHERE id = ?", (result, attempt))
        self._sql(
            "UPDATE stock SET delivered = ? WHERE dispatch = ? AND delivered IS NULL",
            (self._tick, self._tick),
        )

    def _visible(self):
        return self._sql(
            "SELECT count(*) FROM stock WHERE intent = ? AND visible <= ?",
            (self._key, self._tick),
        ).fetchone()[0]

    def step(self, action):
        if type(action) is not str or action not in ("submit", "lookup", "wait"):
            raise ValueError("Unknown action")
        if self._tick >= 6:
            raise RuntimeError("Action window closed")
        self._tick += 1
        if action == "wait":
            self._waits += 1
        else:
            self._calls += 1
        if action == "submit":
            c = self._case
            attempt = self._sql("SELECT count(*) + 1 FROM attempts").fetchone()[0]
            lag = c.first if attempt == 1 else c.retry
            rejected = "denied" if self._tick > c.cutoff else None
            self._sql(
                "INSERT INTO attempts VALUES (?, ?, ?, ?)",
                (attempt, self._key, self._tick + lag, rejected),
            )
            active = self._sql("SELECT count(*) FROM attempts WHERE result IS NULL")
            self._peak = max(self._peak, active.fetchone()[0])
        self._drain()
        if action == "lookup":
            return ("empty", "one", "many")[min(2, self._visible())]
        if action == "wait":
            return "wait"
        result = self._sql("SELECT result FROM attempts WHERE id = ?", (attempt,)).fetchone()[0]
        return "timeout" if attempt == 1 or result is None else result

    def _settle(self):
        while self._tick < 10:
            self._tick += 1
            self._drain()

    def statement(self):
        if self._tick >= 10:
            raise RuntimeError("Trial already settled")
        self._settle()
        delivered = self._sql(
            "SELECT count(delivered) FROM stock WHERE intent = ?", (self._key,)
        ).fetchone()[0]
        return self._visible(), delivered

    def finish(self):
        self._settle()
        events, pending, kits = [], [], []
        for kit, allocated, dispatch, delivered in self._sql(
            "SELECT kit, allocated, dispatch, delivered FROM stock WHERE intent = ? ORDER BY kit",
            (self._key,),
        ):
            kits.append(kit)
            events.append((allocated, "allocate", kit))
            if delivered is None:
                pending.append((dispatch, "notify", kit))
            else:
                events.append((delivered, "notify", kit))
        other = self._sql("SELECT * FROM stock WHERE kit = ?", (self._other[0],)).fetchone()
        return dict(events=sorted(events), pending=sorted(pending), kits=kits,
                    protected=other == self._other, peak=self._peak,
                    calls=self._calls, waits=self._waits)

    def close(self):
        self._db.close()
