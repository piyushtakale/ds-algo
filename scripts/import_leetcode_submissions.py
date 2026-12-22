#!/usr/bin/env python3
"""Save LeetCode submission payloads written to tracking/leetcode-submissions-export.json."""

from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
EXPORT = REPO / "tracking" / "leetcode-submissions-export.json"
SOLUTIONS = REPO / "solutions" / "leetcode"

LANG_EXT = {
    "java": "java",
    "python": "py",
    "python3": "py",
    "c++": "cpp",
    "cpp": "cpp",
    "javascript": "js",
    "typescript": "ts",
    "csharp": "cs",
    "go": "go",
    "rust": "rs",
}


def main() -> int:
    if not EXPORT.is_file():
        print(f"missing {EXPORT}")
        return 1
    data = json.loads(EXPORT.read_text(encoding="utf-8"))
    written = 0
    for row in data.get("submissions", []):
        slug = row.get("slug")
        code = row.get("code")
        lang = (row.get("lang") or "java").lower()
        if not slug or not code:
            continue
        ext = LANG_EXT.get(lang, lang.replace("+", "p"))
        dest = SOLUTIONS / slug / f"Solution.{ext}"
        dest.parent.mkdir(parents=True, exist_ok=True)
        meta = {
            "title": row.get("title"),
            "slug": slug,
            "lang": lang,
            "leetcode_submission_id": row.get("submissionId"),
            "fetched_at": data.get("fetched_at"),
        }
        (dest.parent / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        dest.write_text(code if code.endswith("\n") else code + "\n", encoding="utf-8")
        written += 1
    print(f"wrote {written} solutions under {SOLUTIONS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())