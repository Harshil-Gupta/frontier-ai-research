"""Run against a reviewed Terminal-Bench checkout with leaderboard/src on sys.path."""
from unittest.mock import Mock, patch
from types import ModuleType
import sys

hub = ModuleType("leaderboard.core.hub")
hub.submission_trials = Mock()
with patch.dict(sys.modules, {hub.__name__: hub}):
    from leaderboard.core import metrics


def check():
    first = [dict(id=str(i), task_name="toy", reward=int(i < 2)) for i in range(5)]
    replacement = dict(id="new", task_name="toy", reward=1)
    cases = {
        "stable": (first, 40),
        "reordered": (first[::-1], 40),
        "new identity only": (first[:-1] + [dict(replacement, reward=0)], 40),
        "changed outcome": (first[:-1] + [replacement], 60),
        "extra attempt": (first + [replacement], 50),
    }
    for name, (second, expected) in cases.items():
        record = {"trials": []}
        reader = Mock(side_effect=[first, second])
        with patch.object(metrics, "submission_trials", reader):
            metrics.write_submission_results(record)
        assert reader.call_count == 2
        assert record["trials"] == sorted(t["id"] for t in second)
        saved = record["metrics"]
        assert saved["n_trials"] == 5 and saved["accuracy"] == 40
        replay = metrics.compute_score_metrics(second, record)
        assert replay["accuracy"] == expected
        # Force both reads to see the same frozen data.
        frozen = {"trials": []}
        with patch.object(metrics, "submission_trials", return_value=first):
            metrics.write_submission_results(frozen)
        assert frozen["trials"] == sorted(t["id"] for t in first)
        assert frozen["metrics"] == saved
        print(name, len(record["trials"]), saved["accuracy"], replay["accuracy"])
    with patch.object(metrics, "submission_trials", return_value=first) as reader:
        draft = {}
        metrics.write_submission_results(draft)
        reader.assert_called_once()
        assert "trials" not in draft


if __name__ == "__main__":
    check()
