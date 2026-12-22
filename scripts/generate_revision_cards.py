#!/usr/bin/env python3
"""Generate revision-cards/*.md from tracking/revision-hints.json + solution metadata."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SOLUTIONS = REPO / "solutions" / "leetcode"
CARDS = REPO / "revision-cards"
HINTS_PATH = REPO / "tracking" / "revision-hints.json"


def render_card(slug: str, title: str, difficulty: str, hint: dict) -> str:
    pattern = hint.get("pattern", "General")
    solution_rel = f"solutions/leetcode/{slug}/Solution.java"
    return f"""# {title} (`{slug}`)

**Difficulty:** {difficulty} · **Pattern:** {pattern} · **Last revised:** {date.today().isoformat()}

## What the problem is asking

{hint.get("problem_asks", "").strip()}

## How your solution works

{hint.get("how_your_solution", "").strip()}

## Why this approach is correct

{hint.get("why_it_works", "").strip()}

## Edge cases and common mistakes

{hint.get("edge_cases", "").strip()}

## Time and space

{hint.get("complexity", "").strip()}

## If you forget the code in an interview

{hint.get("memory_hook", "").strip()}

## Links

- [LeetCode problem](https://leetcode.com/problems/{slug}/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/{slug}?list=am-300)
- [Your submission in this repo](../{solution_rel})
"""


def main() -> int:
    if not HINTS_PATH.is_file():
        print(f"missing {HINTS_PATH}")
        return 1
    hints_db = json.loads(HINTS_PATH.read_text(encoding="utf-8"))
    catalog: dict[str, dict] = {}
    cat_path = REPO / "tracking" / "am-300-catalog.json"
    if cat_path.is_file():
        for row in json.loads(cat_path.read_text(encoding="utf-8")):
            catalog[row["slug"]] = row

    written = 0
    for slug, hint in sorted(hints_db.items()):
        meta_path = SOLUTIONS / slug / "metadata.json"
        if not meta_path.is_file():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        title = meta.get("title") or catalog.get(slug, {}).get("title") or slug.replace("-", " ").title()
        difficulty = catalog.get(slug, {}).get("difficulty") or "—"
        card = render_card(slug, title, difficulty, hint)
        (CARDS / f"{slug}.md").write_text(card + "\n", encoding="utf-8")
        written += 1
    print(f"wrote {written} deep revision cards to {CARDS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())