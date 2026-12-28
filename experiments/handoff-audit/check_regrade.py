"""Compare public tau2-bench metadata at the merge of PR 408 and its parent."""
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
import json
from urllib.request import urlopen

REPO = "sierra-research/tau2-bench"
BEFORE = "a1e85084a3960281cb06997594133e8f39ea42a7"
AFTER = "fc0055dc4e0a316c3f83133267fbd6faaa770992"


def get(url):
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def compare(path):
    records = [get(f"https://raw.githubusercontent.com/{REPO}/{rev}/{path}")
               for rev in (BEFORE, AFTER)]
    name = path.split("/")[-2].split("_")[0]
    old, new = [r["results"]["banking_knowledge"] for r in records]
    if old["retrieval_config"] != new["retrieval_config"]:
        raise ValueError(name)
    return name, old["retrieval_config"], old, new


def main():
    commit = get(f"https://api.github.com/repos/{REPO}/commits/{AFTER}")
    paths = [f["filename"] for f in commit["files"] if f["filename"].endswith("/submission.json")]
    if commit["parents"][0]["sha"] != BEFORE or len(paths) != 17:
        raise ValueError("Unexpected change set")
    with ThreadPoolExecutor(5) as pool:
        rows = list(pool.map(compare, paths))
    for metric in ("pass_1", "pass_4"):
        # The release retained an old pass^4 for GLM because trials were missing.
        valid = [r for r in rows if metric != "pass_4" or r[0] != "glm-5-think"]
        for group in sorted({r[1] for r in valid}):
            subset = [r for r in valid if r[1] == group]
            if len(subset) < 2:
                continue
            def score(row, version):
                return round(row[version][metric], 2)
            leaders = []
            for v in (2, 3):
                high = max(score(r, v) for r in subset)
                leaders.append([r[0] for r in subset if score(r, v) == high])
            print(metric, group, len(subset), leaders)
            for a, b in combinations(subset, 2):
                old, new = [score(a, i) - score(b, i) for i in (2, 3)]
                if old * new < 0:
                    print("strict reversal", [(r[0], score(r, 2), score(r, 3)) for r in (a, b)])


if __name__ == "__main__":
    main()
