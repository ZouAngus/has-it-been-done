import sys
import unittest
from pathlib import Path
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/has-it-been-done/scripts"))
from github_sweep import instant, sweep

START = instant("2025-01-01T00:00:00+08:00")
END = instant("2025-01-02T00:00:00+08:00")
EARLY = "2024-12-31T15:59:59Z"
IN = "2024-12-31T16:00:00Z"
LATE = "2025-01-01T16:00:01Z"


def repo(num, created=IN, pushed=IN):
    return dict(id=num, created_at=created, pushed_at=pushed, fork=True)


def response(items, total=None, partial=False):
    return dict(items=items, total_count=len(items) if total is None else total,
                incomplete_results=partial)


def run(*pages):
    seq = iter(pages)
    return sweep(["test"], START, END, lambda url: next(seq), lambda _: None)


class SweepTests(unittest.TestCase):
    def test_boundary_and_dual_match(self):
        page = response([repo(1, EARLY, IN), repo(2, IN, LATE), repo(3),
                         repo(4, EARLY, LATE), repo(5, EARLY, "2025-01-01T16:00:00Z")])
        result = run(page, page)
        self.assertFalse(result["partial"])
        self.assertEqual(result["distinct_repositories"], 4)
        self.assertEqual([q["matched_ids"] for q in result["queries"]], [[2, 3], [1, 3, 5]])
        self.assertTrue(all(r["fork"] for r in result["repositories"]))
        self.assertIn("created:2024-12-31..2025-01-01", result["queries"][0]["query"])
        self.assertIn("pushed:", result["queries"][1]["query"])

    def test_page_overlap_is_incomplete(self):
        first = response([repo(i) for i in range(100)], 101)
        self.assertTrue(run(first, response([repo(99)], 101), response([]))["partial"])
        self.assertFalse(run(first, response([repo(100)], 101), response([]))["partial"])

    def test_missing_fields_and_partial(self):
        self.assertTrue(run(response([]), response([repo(3, pushed=None)]))["partial"])
        self.assertTrue(run(response([], partial=True), response([]))["partial"])
        self.assertTrue(run(response([], total=1001), response([]))["partial"])
        self.assertFalse(run(response([]), response([]))["partial"])

    def test_throttling_preserves_evidence(self):
        def fetch(url):
            if "pushed" in url:
                raise HTTPError(url, 429, "slow down", {"Retry-After": "60"}, None)
            return response([repo(1)])
        result = sweep(["a", "b"], START, END, fetch, lambda _: None)
        self.assertEqual(result["distinct_repositories"], 1)
        self.assertTrue(result["partial"])
        self.assertEqual(result["queries"][1]["pages"][0]["retry_after"], "60")
        self.assertFalse(result["queries"][2]["pages"])

    def test_ambiguous_time_rejected(self):
        with self.assertRaises(ValueError):
            instant("2025-01-01T00:00:00")
        with self.assertRaises(ValueError):
            sweep(["x"], END, START)


if __name__ == "__main__":
    unittest.main()
