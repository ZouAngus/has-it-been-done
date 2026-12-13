"""Collect public GitHub repository candidates, keeping incomplete searches visible."""
import argparse
import json
import math
import sys
import time
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def instant(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.utcoffset() is None:
        raise ValueError("Provide an explicit UTC offset or Z")
    return dt.astimezone(timezone.utc)


def download(url):
    req = Request(url, headers={"User-Agent": "has-it-been-done",
                                "Accept": "application/vnd.github+json"})
    with urlopen(req, timeout=25) as response:
        return json.load(response)


def sweep(terms, start, end, fetch=download, pause=time.sleep):
    if start > end:
        raise ValueError("start must precede end")
    dates = f"{start.date()}..{end.date()}"
    queries, repos = [], {}
    stop = False
    for term in dict.fromkeys(terms):
        for field in ("created", "pushed"):
            query = f"{term} in:name,description fork:true {field}:{dates}"
            log = dict(query=query, pages=[], matched_ids=[], issues=[])
            queries.append(log)
            issues = log["issues"]
            if stop:
                issues.append("Skipped after access limit")
                continue
            seen, matches = set(), set()
            expected = None
            for page in range(1, 11):
                params = dict(q=query, per_page=100, page=page, sort="updated", order="desc")
                url = "https://api.github.com/search/repositories?" + urlencode(params)
                entry = dict(url=url)
                if len(queries) > 1 or page > 1:
                    pause(6.5)
                log["pages"].append(entry)
                try:
                    data = fetch(url)
                    total, items = data["total_count"], data["items"]
                    entry.update(total=total, returned=len(items), ids=[])
                    if expected is None:
                        expected = total
                        if total > 1000:
                            issues.append("Result cap exceeded. Split this query")
                    if expected != total:
                        issues.append("Count changed during pagination")
                    if data["incomplete_results"]:
                        issues.append(f"Page {page} incomplete")
                    for item in items:
                        rid = item["id"]
                        entry["ids"].append(rid)
                        seen.add(rid)
                        stamp = item.get(field + "_at")
                        if not stamp:
                            issues.append(f"Unknown {field} date for {rid}")
                            continue
                        if start <= instant(stamp) <= end:
                            matches.add(rid)
                            if rid not in repos:
                                repos[rid] = {k: item.get(k) for k in (
                                    "id", "full_name", "html_url", "fork",
                                    "created_at", "pushed_at", "updated_at")}
                                repos[rid]["matches"] = []
                            repos[rid]["matches"].append(
                                dict(term=term, field=field, timestamp=stamp))
                    if page >= math.ceil(expected / 100) or not items:
                        break
                except HTTPError as exc:
                    exc.close()
                    issues.append(f"HTTP {exc.code}")
                    if exc.headers:
                        entry["retry_after"] = exc.headers.get("Retry-After")
                        entry["rate_limit_reset"] = exc.headers.get("X-RateLimit-Reset")
                    stop = exc.code in (403, 429)
                    break
                except (OSError, KeyError, ValueError, TypeError) as exc:
                    issues.append(str(exc))
                    break
            if expected is not None and len(seen) != expected:
                issues.append("Distinct IDs differ from reported count")
            log["matched_ids"] = sorted(matches)
    return dict(start_utc=start.isoformat(), end_utc=end.isoformat(),
                checked_utc=datetime.now(timezone.utc).isoformat(),
                partial=any(q["issues"] for q in queries), queries=queries,
                distinct_repositories=len(repos), repositories=list(repos.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--term", action="append", required=True)
    for flag in ("--start", "--end"):
        parser.add_argument(flag, type=instant, required=True)
    args = parser.parse_args()
    if args.start > args.end or any(not t.strip() for t in args.term):
        parser.error("Use nonempty terms and an ordered time window")
    result = sweep(args.term, args.start, args.end)
    print(json.dumps(result, indent=2))
    return int(result["partial"])


if __name__ == "__main__":
    sys.exit(main())
