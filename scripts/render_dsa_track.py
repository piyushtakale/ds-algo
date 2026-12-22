#!/usr/bin/env python3
"""Rebuild job-prep/02_DSA_Track.md problem bullets into linked tables."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TRACK = REPO / "job-prep" / "02_DSA_Track.md"
CATALOG = REPO / "tracking" / "am-300-catalog.json"
LC_SLUGS = REPO / "tracking" / "leetcode-ac-slugs.json"
EXPORT = REPO / "tracking" / "leetcode-submissions-export.json"


def slugify(title: str) -> str:
    s = title.strip().lower()
    s = s.replace("–", "-").replace("—", "-")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def build_title_map() -> dict[str, str]:
    mapping: dict[str, str] = {}
    if CATALOG.is_file():
        for row in json.loads(CATALOG.read_text(encoding="utf-8")):
            mapping[row["title"].lower()] = row["slug"]
    if EXPORT.is_file():
        for row in json.loads(EXPORT.read_text(encoding="utf-8")).get("submissions", []):
            if row.get("title") and row.get("slug"):
                mapping[row["title"].lower()] = row["slug"]
    # manual aliases in track file
    aliases = {
        "two sum ii - input array is sorted": "two-sum-ii-input-array-is-sorted",
        "remove all adjacent duplicates in string": "remove-all-adjacent-duplicates-in-string",
        "range sum query - immutable": "range-sum-query-immutable",
        "kth largest element in a stream": "kth-largest-element-in-a-stream",
    }
    mapping.update(aliases)
    return mapping


def resolve_slug(title: str, title_map: dict[str, str], am_slugs: set[str]) -> str | None:
    key = title.lower().strip()
    if key in title_map:
        slug = title_map[key]
        return slug
    cand = slugify(title)
    if cand in am_slugs:
        return cand
    # try without punctuation variants
    for t, s in title_map.items():
        if slugify(t) == cand:
            return s
    return cand if cand else None


def row(title: str, slug: str | None, solved: set[str], am_slugs: set[str]) -> str:
    if not slug:
        return f"| {title} | — | — | Unknown slug | — | — |"
    lc = f"[LC](https://leetcode.com/problems/{slug}/)"
    am = (
        f"[AM](https://algomaster.io/practice/dsa/{slug}?list=am-300)"
        if slug in am_slugs
        else "—"
    )
    if slug in solved:
        status = "Solved"
        sol_path = f"../../solutions/leetcode/{slug}/Solution.java"
        sol = f"[Solution]({sol_path})" if (REPO / "solutions" / "leetcode" / slug).exists() else "—"
        rev = f"[Card](../../revision-cards/{slug}.md)"
    else:
        status = "Not solved yet"
        sol = "—"
        rev = "—"
    return f"| {title} | {lc} | {am} | {status} | {sol} | {rev} |"


TABLE_HEADER = (
    "| Problem | LeetCode | AlgoMaster | Status | Repo solution | Revision |\n"
    "|---------|----------|------------|--------|---------------|----------|"
)


def transform(text: str) -> str:
    title_map = build_title_map()
    am_slugs = set()
    if CATALOG.is_file():
        am_slugs = {r["slug"] for r in json.loads(CATALOG.read_text(encoding="utf-8"))}
    solved = set(json.loads(LC_SLUGS.read_text(encoding="utf-8")).get("slugs", []))

    out_lines: list[str] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^\*\*(Easy|Medium|Hard|Fixed Window|Variable Window|DFS Traversals|BFS Traversals|BST|DFS|BFS|1D DP|2D DP):\*\*\s*$", line)
        if m:
            label = m.group(1)
            out_lines.append(f"**{label}:**")
            out_lines.append("")
            out_lines.append(TABLE_HEADER)
            i += 1
            while i < len(lines) and lines[i].startswith("- "):
                title = lines[i][2:].strip()
                slug = resolve_slug(title, title_map, am_slugs)
                out_lines.append(row(title, slug, solved, am_slugs))
                i += 1
            out_lines.append("")
            continue
        out_lines.append(line)
        i += 1
    return "\n".join(out_lines) + "\n"


def main() -> int:
    text = TRACK.read_text(encoding="utf-8")
    if "| LeetCode | AlgoMaster |" in text and "Not solved yet" in text:
        # idempotent: still re-render
        pass
    TRACK.write_text(transform(text), encoding="utf-8")
    print(f"updated {TRACK}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())