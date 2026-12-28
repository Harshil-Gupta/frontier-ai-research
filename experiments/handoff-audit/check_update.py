"""Check the three cited submission records around tau2-bench PR 334."""
import json
from urllib.request import urlopen

REPO = "https://raw.githubusercontent.com/sierra-research/tau2-bench"
BEFORE = "5a8fce3d52ba27f526dc98ec593d9c42544314d2"
AFTER = "c42db6cc223ef37c02ef2fb2f605ae0a4ca9afd6"
NAMES = ("gpt-5-2-none_sierra_2026-02-26", "claude-sonnet-4-5_sierra_2026-02-26",
         "glm-5-think_sierra_2026-03-02")


def submission(rev, name):
    url = f"{REPO}/{rev}/web/leaderboard/public/submissions/{name}/submission.json"
    with urlopen(url, timeout=30) as response:
        record = json.load(response)
    scores = record["results"]["retail"]
    return scores["pass_1"], scores["pass_4"], record["trajectory_files"]["retail"]


if __name__ == "__main__":
    before, after = [[submission(rev, n) for n in NAMES] for rev in (BEFORE, AFTER)]
    if before[1:] != after[1:] or before[0][2] != after[0][2]:
        raise ValueError("Comparator or filename changed")
    for i, name in enumerate(NAMES):
        print(name, before[i][:2], after[i][:2])
        if i and not all(before[0][k] < before[i][k] < after[0][k] for k in (0, 1)):
            raise ValueError("Order change did not reproduce")
