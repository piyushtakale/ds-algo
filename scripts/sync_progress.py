#!/usr/bin/env python3
"""
Sync AM-300 progress from AlgoMaster catalog + LeetCode (+ optional AlgoMaster account).

Environment (optional, for per-problem status):
  LEETCODE_SESSION   — leetcode.com session cookie
  LEETCODE_CSRF      — csrftoken cookie (recommended with session)
  ALGOMASTER_SESSION — algomaster.io session (for site-specific solved markers)

Public APIs always used when possible:
  - AlgoMaster catalog (embedded in HTML)
  - LeetCode aggregate AC counts (username below)
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = REPO_ROOT / "tracking" / "am-300-catalog.json"
PROGRESS_PATH = REPO_ROOT / "tracking" / "am-300-progress.json"
SUMMARY_MD = REPO_ROOT / "tracking" / "PROGRESS.md"
LEETCODE_SLUGS_CACHE = REPO_ROOT / "tracking" / "leetcode-ac-slugs.json"
ALGOMASTER_PROGRESS_CACHE = REPO_ROOT / "tracking" / "algomaster-progress.json"

LEETCODE_USER = os.environ.get("LEETCODE_USERNAME", "piyushtakale")
GRAPHQL_URL = "https://leetcode.com/graphql"
ALGOMASTER_PROGRESS_URL = "https://algomaster.io/api/v1/practice/dsa-patterns"

PROBLEM_RE = re.compile(
    r'\{\\"id\\":\\"(\d+)\\",\\"title\\":\\"([^\\]+)\\",\\"external_link\\":\\"([^\\]+)\\"'
    r'[^}]*?\\"difficulty\\":\\"(Easy|Medium|Hard)\\"[^}]*?\\"lists\\":\[([^\]]*)\]'
)


def http_json(
    url: str,
    *,
    method: str = "GET",
    data: dict | None = None,
    headers: dict | None = None,
) -> dict:
    hdrs = {"User-Agent": "ds-algo-tracker/1.0", "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    cmd = ["curl", "-sSL", url, "-m", "60"]
    for k, v in hdrs.items():
        cmd.extend(["-H", f"{k}: {v}"])
    if data is not None:
        cmd.extend(["-X", method, "-H", "Content-Type: application/json", "-d", json.dumps(data)])
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise urllib.error.URLError(result.stderr.strip() or f"curl exit {result.returncode}")
    return json.loads(result.stdout)


def load_catalog() -> list[dict]:
    if CATALOG_PATH.is_file():
        return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "fetch_am300_catalog", REPO_ROOT / "scripts" / "fetch_am300_catalog.py"
    )
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    catalog = mod.parse_catalog(mod.fetch_html())
    CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CATALOG_PATH.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    return catalog


def leetcode_public_stats(username: str) -> dict:
    query = """
    query stats($username: String!) {
      matchedUser(username: $username) {
        submitStats { acSubmissionNum { difficulty count } }
      }
    }
    """
    payload = http_json(GRAPHQL_URL, data={"query": query, "variables": {"username": username}})
    stats = payload.get("data", {}).get("matchedUser", {}).get("submitStats", {})
    by_diff = {row["difficulty"]: row["count"] for row in stats.get("acSubmissionNum", [])}
    return {
        "total": by_diff.get("All", 0),
        "easy": by_diff.get("Easy", 0),
        "medium": by_diff.get("Medium", 0),
        "hard": by_diff.get("Hard", 0),
    }


def leetcode_recent_ac_slugs(username: str, limit: int = 50) -> set[str]:
    query = """
    query recent($username: String!, $limit: Int!) {
      recentAcSubmissionList(username: $username, limit: $limit) {
        titleSlug
      }
    }
    """
    payload = http_json(
        GRAPHQL_URL, data={"query": query, "variables": {"username": username, "limit": limit}}
    )
    rows = payload.get("data", {}).get("recentAcSubmissionList") or []
    return {r["titleSlug"] for r in rows if r.get("titleSlug")}


def leetcode_ac_slugs_from_cache() -> set[str]:
    path = Path(os.environ.get("LEETCODE_SLUGS_FILE", str(LEETCODE_SLUGS_CACHE)))
    if not path.is_file():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    slugs = data.get("slugs") or []
    return {s for s in slugs if isinstance(s, str)}


def leetcode_ac_slugs_authenticated() -> set[str]:
    session = os.environ.get("LEETCODE_SESSION")
    if not session:
        return set()
    csrf = os.environ.get("LEETCODE_CSRF", "")
    cookie = f"LEETCODE_SESSION={session}"
    if csrf:
        cookie += f"; csrftoken={csrf}"

    query = """
    query problemsetQuestionList($skip: Int!, $limit: Int!, $filters: QuestionListFilterInput) {
      questionList(categorySlug: "all-code-essentials", skip: $skip, limit: $limit, filters: $filters) {
        totalNum
        questions: data { titleSlug status }
      }
    }
    """
    headers = {"Cookie": cookie}
    if csrf:
        headers["x-csrftoken"] = csrf

    slugs: set[str] = set()
    skip = 0
    page_size = 100
    while True:
        variables = {"skip": skip, "limit": page_size, "filters": {"status": "AC"}}
        payload = http_json(
            GRAPHQL_URL,
            data={"query": query, "variables": variables},
            headers=headers,
        )
        if payload.get("errors"):
            raise RuntimeError(f"LeetCode GraphQL: {payload['errors']}")
        block = payload["data"]["questionList"]
        for row in block["questions"]:
            st = (row.get("status") or "").lower()
            if st in ("ac", "accepted"):
                slugs.add(row["titleSlug"])
        skip += page_size
        if skip >= block["totalNum"]:
            break
    return slugs


def algomaster_solved_ids_from_cache() -> set[str]:
    path = Path(os.environ.get("ALGOMASTER_PROGRESS_FILE", str(ALGOMASTER_PROGRESS_CACHE)))
    if not path.is_file():
        return set()
    data = json.loads(path.read_text(encoding="utf-8"))
    ids = data.get("completed_problem_ids") or []
    return {str(i) for i in ids}


def algomaster_solved_ids_api() -> set[str]:
    session = os.environ.get("ALGOMASTER_SESSION")
    if not session:
        return set()
    headers = {"Cookie": f"session={session}"}
    try:
        payload = http_json(ALGOMASTER_PROGRESS_URL, headers=headers)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"AlgoMaster API HTTP {exc.code}") from exc
    if isinstance(payload, dict) and "error" in payload:
        raise RuntimeError(payload["error"])
    if not isinstance(payload, list):
        return set()
    return {str(row["problem_id"]) for row in payload if row.get("is_completed")}


def algomaster_solved_ids() -> set[str]:
    ids = algomaster_solved_ids_api()
    if ids:
        return ids
    return algomaster_solved_ids_from_cache()


def write_summary_md(meta: dict, summary: dict, am300_solved: int) -> None:
    lines = [
        "# AM-300 progress",
        "",
        f"Last synced: **{meta['last_synced']}**",
        "",
        "## Summary",
        "",
        f"| Metric | Value |",
        f"|--------|------:|",
        f"| AM-300 total | {summary['am300_total']} |",
        f"| AM-300 marked solved (this repo) | {am300_solved} |",
        f"| LeetCode AC (all problems) | {summary['leetcode_ac_total']} |",
        f"| LeetCode AC on AM-300 list | {summary['am300_solved_on_leetcode']} |",
        f"| AlgoMaster marked on AM-300 | {summary.get('am300_solved_on_algomaster', 0)} |",
        f"| Either source (union) | {summary['am300_solved_in_repo']} |",
        "",
        "## Sources",
        "",
        f"- Primary sheet: [{meta['algomaster_url']}]({meta['algomaster_url']})",
        f"- LeetCode: https://leetcode.com/u/{meta['leetcode_username']}/",
        "",
        "Re-run: `python3 scripts/sync_progress.py`",
        "",
    ]
    if not meta.get("leetcode_session") and not meta.get("leetcode_slugs_cache"):
        lines.extend(
            [
                "> Set `LEETCODE_SESSION` or update `tracking/leetcode-ac-slugs.json` for per-problem LeetCode sync.",
                "",
            ]
        )
    SUMMARY_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    catalog = load_catalog()
    lc_stats = leetcode_public_stats(LEETCODE_USER)
    lc_slugs = leetcode_ac_slugs_authenticated()
    if not lc_slugs:
        lc_slugs = leetcode_ac_slugs_from_cache()
    if not lc_slugs:
        lc_slugs = leetcode_recent_ac_slugs(LEETCODE_USER)
    am_solved_ids = algomaster_solved_ids()

    problems_out = []
    am300_on_lc = 0
    am_solved_count = 0
    catalog_slugs = {p["slug"] for p in catalog}

    for p in sorted(catalog, key=lambda x: (x["difficulty"], x["title"])):
        slug = p["slug"]
        sources: list[str] = []
        status = "todo"
        am_status = "unknown"

        if slug in lc_slugs:
            status = "solved"
            sources.append("leetcode")
        if p["id"] in am_solved_ids:
            am_status = "solved"
            if "algomaster" not in sources:
                sources.append("algomaster")
            if status != "solved":
                status = "solved"

        if status == "solved" and slug in catalog_slugs:
            am_solved_count += 1
        if slug in lc_slugs and slug in catalog_slugs:
            am300_on_lc += 1

        problems_out.append(
            {
                "id": p["id"],
                "title": p["title"],
                "slug": slug,
                "difficulty": p["difficulty"],
                "leetcode_url": f"https://leetcode.com/problems/{slug}/",
                "algomaster_url": f"https://algomaster.io/practice/dsa/{slug}?list=am-300",
                "status": status,
                "algomaster_status": am_status,
                "sources": sources,
                "revision_card": f"revision-cards/{slug}.md"
                if status == "solved"
                else None,
            }
        )

    meta = {
        "leetcode_username": LEETCODE_USER,
        "algomaster_list": "am-300",
        "algomaster_url": "https://algomaster.io/practice/dsa-patterns?tab=am-300",
        "last_synced": date.today().isoformat(),
        "leetcode_session": bool(os.environ.get("LEETCODE_SESSION")),
        "leetcode_slugs_cache": LEETCODE_SLUGS_CACHE.is_file(),
        "algomaster_session": bool(os.environ.get("ALGOMASTER_SESSION")),
        "algomaster_progress_cache": ALGOMASTER_PROGRESS_CACHE.is_file(),
    }
    summary = {
        "am300_total": len(catalog),
        "leetcode_ac_total": lc_stats["total"],
        "leetcode_ac_easy": lc_stats["easy"],
        "leetcode_ac_medium": lc_stats["medium"],
        "leetcode_ac_hard": lc_stats["hard"],
        "am300_solved_in_repo": am_solved_count,
        "am300_solved_on_leetcode": am300_on_lc,
        "am300_solved_on_algomaster": sum(
            1 for p in problems_out if p["algomaster_status"] == "solved"
        ),
        "algomaster_marked": sum(1 for p in problems_out if p["algomaster_status"] == "solved"),
        "sync_note": (
            "LeetCode slugs from session, tracking/leetcode-ac-slugs.json, or public recent API."
        ),
    }

    PROGRESS_PATH.parent.mkdir(parents=True, exist_ok=True)
    PROGRESS_PATH.write_text(
        json.dumps({"meta": meta, "summary": summary, "problems": problems_out}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    write_summary_md(meta, summary, am_solved_count)
    print(f"wrote {PROGRESS_PATH}")
    print(f"wrote {SUMMARY_MD}")
    print(
        f"AM-300 solved: {am_solved_count}/{len(catalog)} "
        f"(LeetCode slugs known: {len(lc_slugs)}, LC AC total: {lc_stats['total']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())