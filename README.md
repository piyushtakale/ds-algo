# ds-algo

Data structures and algorithms in **C++**, **Java**, and **Python**, plus structured interview prep and practice tracking.

## What this repo is

| Area | Location |
|------|----------|
| Implementations (C++ / Java / Python) | `c++ds/`, `javads/`, `pythonds/` |
| **16-week SDE2/SDE3 job prep** (from [fitness repo](https://github.com/piyushtakale/fitness/tree/main/build-what-matters/skill-growth/sde2-sde3-job-prep)) | [`job-prep/`](job-prep/) |
| **AlgoMaster 300** progress | [`tracking/`](tracking/) — [sheet on AlgoMaster](https://algomaster.io/practice/dsa-patterns?tab=am-300) |
| LeetCode solutions (your AC code) | [`solutions/leetcode/`](solutions/leetcode/) |
| Quick revision (no code) | [`revision-cards/`](revision-cards/) |

The job prep files (`00_INDEX`, schedule, DSA/HLD tracks) describe your **overall goal**: 300+ DSA problems, system design, project work, and job search on a 16-week calendar. This repo is the **DSA execution home**: code, AM-300 checklist, and revision notes.

## Quick start

```bash
# Refresh AM-300 problem list + progress summary
python3 scripts/fetch_am300_catalog.py
python3 scripts/sync_progress.py
```

See [`tracking/README.md`](tracking/README.md) for optional LeetCode / AlgoMaster session cookies (full per-problem sync).

**LeetCode:** [piyushtakale](https://leetcode.com/u/piyushtakale/) — aggregate AC count is synced publicly; set `LEETCODE_SESSION` for all accepted slugs on the AM-300 list.

## After you solve a problem

Say the **LeetCode title** (e.g. *"Best Time to Buy and Sell Stock II"*) — the agent uses [`.cursor/skills/import-leetcode-solution`](.cursor/skills/import-leetcode-solution/SKILL.md) to pull your AC submission, save it under `solutions/leetcode/`, write a revision card, and refresh [`job-prep/02_DSA_Track.md`](job-prep/02_DSA_Track.md).

Legacy implementations may still live in `javads/`, `pythonds/`, or `c++ds/`.

## Job prep index

Start at [`job-prep/00_README.md`](job-prep/00_README.md) and [`job-prep/00_INDEX.md`](job-prep/00_INDEX.md).