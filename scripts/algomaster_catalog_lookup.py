#!/usr/bin/env python3
"""Print AlgoMaster problem id for a LeetCode slug on the AM-300 sheet."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CATALOG = REPO / "tracking" / "am-300-catalog.json"


def am300_row_for_slug(slug: str) -> dict | None:
    if not CATALOG.is_file():
        return None
    for row in json.loads(CATALOG.read_text(encoding="utf-8")):
        if row.get("slug") != slug:
            continue
        if "am_300" in row.get("lists", []):
            return row
    return None


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: algomaster_catalog_lookup.py <leetcode-slug>", file=sys.stderr)
        return 2
    slug = argv[1].strip()
    row = am300_row_for_slug(slug)
    if not row:
        print(f"not_on_am300:{slug}")
        return 1
    print(row["id"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))