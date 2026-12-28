"""Post-result audit. SQL counts from the reduced inputs, independent of analysis.py."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import json
import sqlite3
from collect import load, check, digest, encode

OUT = Path(__file__).resolve().parent/"runs"/"2026-12-27-b1"


def main():
    src = load("test")
    data = src["data"]
    counts = json.loads((OUT/"counts.json").read_bytes())
    check(digest(encode(src))==counts["input"]["test"], "wrong cache")
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE candidate (id TEXT, p INT, r INT, kind TEXT, c REAL, f REAL, y INT)")
    con.executemany("INSERT INTO candidate VALUES(?,?,?,?,?,?,?)",
                    ((key,*v) for key,rows in data.items() for v in rows))
    check(con.execute("SELECT COUNT(*),COUNT(DISTINCT id),SUM(y) FROM candidate").fetchone()
          == (2122,476,1213), "source totals")
    check(con.execute("SELECT COUNT(*) FROM (SELECT id FROM candidate GROUP BY id "
                      "HAVING min(p)<>1 OR max(p)<>count(*) OR count(distinct kind)<>count(*))").fetchone()
          == (0,), "alternative sorting assumes unique types and contiguous ranks")
    choice = json.loads((OUT/"manifest.json").read_bytes())["choice"]["policy"]
    check(choice == "types:add_answer_completeness_check,add_multihop_decomposition",
          "crosscheck specific to frozen policy")
    con.execute("""CREATE VIEW rankings AS
     SELECT *, row_number() OVER (PARTITION BY id ORDER BY c DESC, p) AS conf,
      row_number() OVER (PARTITION BY id ORDER BY
       CASE kind WHEN 'add_answer_completeness_check' THEN 0
                 WHEN 'add_multihop_decomposition' THEN 1 ELSE 2 END, p) AS cheap,
      row_number() OVER (PARTITION BY id ORDER BY f DESC, y ASC, p) AS worst,
      row_number() OVER (PARTITION BY id ORDER BY f DESC, y DESC, p) AS best
     FROM candidate""")
    ledger = {row["id"]:row for row in map(json.loads,(OUT/"decisions.jsonl").read_bytes().splitlines())}
    check(len(ledger)==476,"ledger IDs")
    for cap in (1,2):
        rows = con.execute("""SELECT id,MAX(y*(p<=?)),MAX(y*(r<=?)),MAX(y*(conf<=?)),
                               MAX(y*(cheap<=?)),MAX(y*(worst<=?)),MAX(y*(best<=?)),MAX(y)
                               FROM rankings GROUP BY id""",(cap,)*6).fetchall()
        check(sum(row[7] for row in rows)==counts['ceiling'],"wrong ceiling")
        for j, name in enumerate(('generator','learned','confidence','cheap'),1):
            for row in rows:
                saved = ledger[row[0][:16]]
                expected_steps = 1 if cap==1 or saved['1'][name][0] else 2
                check([row[j],expected_steps]==saved[str(cap)][name],"trace outcome mismatch")
            check(sum(row[j] for row in rows)==counts[str(cap)][name]['hits'],"aggregate mismatch")
        tally = Counter((row[2],row[1]) for row in rows)
        w,l=tally[1,0],tally[0,1]
        prob=min(1,2*sum(comb(w+l,i) for i in range(min(w,l)+1))/2**(w+l))
        print("cap",cap,"learned vs generator",dict(sorted(tally.items())),
              "exact p",round(prob,6),"learned tie extremes",sum(row[5] for row in rows),
              sum(row[6] for row in rows))
    print("Verified 476 trace records for four rankings at both budgets.")
    # Post hoc equal-total-attempt comparison requested by the independent review.
    n = len(ledger)
    first = counts["1"]["generator"]["hits"]
    remain = n-first
    successes = counts["2"]["generator"]["hits"]-first
    retries = counts["2"]["learned"]["attempts"]-n
    check(0 <= retries <= remain, "budget outside generator two-try range")
    distribution = [Fraction(comb(successes,k)*comb(remain-successes,retries-k),
                             comb(remain,retries)) for k in range(min(retries,successes)+1)]
    check(sum(distribution)==1, "retry probability mass")
    expected = sum((first+k)*weight for k,weight in enumerate(distribution))
    check(expected==first+Fraction(retries*successes,remain), "mean without replacement")
    limits = [first+next(k for k in range(len(distribution))
                         if sum(distribution[:k+1])>=p) for p in (Fraction(1,40),Fraction(39,40))]
    print("Post hoc uniform allocation of",retries,"generator retries. Expected",round(float(expected),4),
          "central 95% of random allocations", limits)
    con.close()


if __name__ == "__main__":
    main()
