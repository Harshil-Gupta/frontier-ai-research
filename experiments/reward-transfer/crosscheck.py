"""Independent SQL verification of the held-out contrasts in the R1 record."""
from pathlib import Path
from hashlib import sha256
import json
import sqlite3

HERE = Path(__file__).resolve().parent
RUN = HERE / "runs" / "2026-12-27-r1"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def compare(val, reference):
    require(abs(val-reference)<0.000001, "numeric disagreement")


def main():
    expected = json.loads((RUN/"counts.json").read_bytes())
    parameters = json.loads((RUN/"manifest.json").read_bytes())["inputs"]
    rev = parameters["url"].split("/experiments/")[0].split("/")[-1]
    binary = (HERE.parents[1]/".local"/"reward-transfer"/(rev+".json")).read_bytes()
    require(sha256(binary).hexdigest()==parameters["numeric"],"different input")
    data = json.loads(binary)
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE ev (suite,arm,seed,step,item,repo,passed,cap,PRIMARY KEY(suite,arm,seed,step,item))")
    rows = []
    for suite, full, step, item, count in data["counts"]:
        arm, _, s = full.partition("_s")
        rows.append((suite,arm,int(s or 0),step,item,data["tasks"][item][1],count,2 if suite=="pro" else 4))
    db.executemany("INSERT INTO ev VALUES (?,?,?,?,?,?,?,?)",rows)
    require(db.execute("SELECT SUM(cap) FROM ev").fetchone()[0]==76032,"row count")
    dev = db.execute("""WITH ranked AS (
        SELECT arm,seed,step,ROW_NUMBER() OVER (PARTITION BY arm,seed ORDER BY sum(passed) DESC,step DESC) pos
        FROM ev WHERE suite='dev100' GROUP BY arm,seed,step)
        SELECT arm,seed,step FROM ranked WHERE pos=1""").fetchall()
    require(len(dev)==13, "checkpoints")
    for arm, seed, step in dev:
        name = arm+(f"_s{seed}" if seed else "")
        require(expected["records"][name]["selected"]==step, "dev selection")
    db.execute("""CREATE VIEW matched AS
      SELECT a.suite suite,a.arm treatment,b.arm control,a.repo repo,a.seed seed,
             100.0*(a.passed-b.passed)/a.cap diff,
             100.0*((a.passed>0)-(b.passed>0)) at_least,
             100.0*((a.passed=a.cap)-(b.passed=b.cap)) every
      FROM ev a JOIN ev b USING (suite,seed,item)
      WHERE a.suite!='dev100' AND a.seed>0""")
    checks=0
    for label, pair in expected["comparisons"].items():
        for suite, target in pair.items():
            cond = " FROM matched WHERE suite=? AND treatment=? AND control=?"
            args = [suite, *label.split("_vs_")]
            def sql(select, extra="", tail=()):
                return db.execute("SELECT "+select+cond+extra, args+list(tail)).fetchall()
            average, any_, all_, n = sql("AVG(diff),AVG(at_least),AVG(every),COUNT(*)")[0]
            compare(average,target["pp"])
            compare(any_,target["any_pass"]["pp"])
            compare(all_,target["all_pass"]["pp"])
            require(n==target["any_pass"]["of"]==target["all_pass"]["of"],"denominator")
            repo_scores = sql("repo,AVG(diff)"," GROUP BY repo ORDER BY repo")
            compare(sum(v for _,v in repo_scores)/len(repo_scores), target["equal_repo_pp"])
            for index,(repo, mean) in enumerate(repo_scores,1):
                info=target["repositories"][f"R{index:02}"]
                compare(mean,info["pp"])
                compare(sql("AVG(diff)"," AND repo<>?",[repo])[0][0],info["omit_pp"])
            for s in (1,2,3):
                compare(sql("AVG(diff)"," AND seed<>?",[s])[0][0],target["omit_seed_pp"][s-1])
                compare(sql("AVG(diff)"," AND seed=?",[s])[0][0],target["seed_pp"][s-1])
            checks+=1
    db.close()
    require(checks==8, "expected four paired contrasts on two suites")
    print("Matched 13 checkpoint choices, 8 suite contrasts, paired seeds, repository omissions, any and all endpoints.")


if __name__=="__main__":
    main()
