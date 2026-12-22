#!/usr/bin/env python3
"""Fetch AlgoMaster 300 problem catalog from the public DSA patterns page."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = REPO_ROOT / "tracking" / "am-300-catalog.json"
PAGE_URL = "https://algomaster.io/practice/dsa-patterns?tab=am-300"

PROBLEM_RE = re.compile(
    r'\{\\"id\\":\\"(\d+)\\",\\"title\\":\\"([^\\]+)\\",\\"external_link\\":\\"([^\\]+)\\"'
    r'[^}]*?\\"difficulty\\":\\"(Easy|Medium|Hard)\\"[^}]*?\\"lists\\":\[([^\]]*)\]'
)


def fetch_html() -> str:
    result = subprocess.run(
        ["curl", "-sSL", PAGE_URL, "-m", "60", "-H", "User-Agent: ds-algo-tracker/1.0"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"curl exit {result.returncode}")
    return result.stdout


def parse_catalog(html: str, list_id: str = "am_300") -> list[dict]:
    problems: list[dict] = []
    seen: set[str] = set()
    for m in PROBLEM_RE.finditer(html):
        lists = re.findall(r"am_\d+", m.group(5).replace("\\", ""))
        if list_id not in lists:
            continue
        slug = m.group(3)
        if slug in seen:
            continue
        seen.add(slug)
        problems.append(
            {
                "id": m.group(1),
                "title": m.group(2),
                "slug": slug,
                "difficulty": m.group(4),
                "lists": lists,
            }
        )
    return problems


def main() -> int:
    html = fetch_html()
    catalog = parse_catalog(html)
    if len(catalog) != 300:
        print(
            f"warning: expected 300 AM-300 problems, parsed {len(catalog)}",
            file=sys.stderr,
        )
    CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CATALOG_PATH.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(catalog)} problems to {CATALOG_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())