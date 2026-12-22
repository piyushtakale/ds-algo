#!/usr/bin/env python3
"""Resolve problem title → slug; merge single submission into export JSON."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
EXPORT = REPO / "tracking" / "leetcode-submissions-export.json"
CATALOG = REPO / "tracking" / "am-300-catalog.json"
EXPORT_FETCH = REPO / "tracking" / "leetcode-submission-fetch-request.json"


def slugify(title: str) -> str:
    s = title.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def resolve_slug(title: str) -> str | None:
    key = title.lower().strip()
    if CATALOG.is_file():
        for row in json.loads(CATALOG.read_text(encoding="utf-8")):
            if row["title"].lower() == key:
                return row["slug"]
    if EXPORT.is_file():
        for row in json.loads(EXPORT.read_text(encoding="utf-8")).get("submissions", []):
            if row.get("title", "").lower() == key:
                return row["slug"]
    return slugify(title)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("usage: import_problem_by_name.py \"Problem Title\"", file=sys.stderr)
        return 2
    title = " ".join(argv[1:])
    slug = resolve_slug(title)
    if not slug:
        print(f"could not resolve slug for: {title}", file=sys.stderr)
        return 1
    EXPORT_FETCH.write_text(
        json.dumps({"title": title, "slug": slug, "status": "pending_browser_fetch"}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(slug)
    print(f"Next: fetch AC submission for slug `{slug}` on leetcode.com (logged-in browser),")
    print("append to tracking/leetcode-submissions-export.json, then run:")
    print("  python3 scripts/import_leetcode_submissions.py")
    print("  python3 scripts/bootstrap_revision_hints.py  # optional if new slug")
    print("  python3 scripts/generate_revision_cards.py")
    print("  python3 scripts/render_dsa_track.py")
    print("  python3 scripts/sync_progress.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))