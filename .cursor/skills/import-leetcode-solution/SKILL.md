---
name: import-leetcode-solution
description: >-
  Import a solved LeetCode problem into ds-algo by title: fetch AC submission,
  save under solutions/leetcode/, write revision card, mark AM-300 complete on
  AlgoMaster when applicable, refresh 02_DSA_Track tables and progress. Use when
  the user names a LeetCode problem (e.g. "Best Time to Buy and Sell Stock II")
  or asks to archive/sync a solution.
---

# Import LeetCode solution (ds-algo)

Repeatable workflow for this repository when the user gives a **problem title string**.

## Preconditions

- User is signed into **leetcode.com** in the Cursor browser (session cookies).
- User is signed into **algomaster.io** in the Cursor browser (needed to tick AM-300 checkboxes).
- Repo root: `ds-algo`.

## Steps

### 1. Resolve slug (and AlgoMaster id)

```bash
python3 scripts/import_problem_by_name.py "Best Time to Buy and Sell Stock II"
python3 scripts/algomaster_catalog_lookup.py SLUG_HERE
```

- First command prints the LeetCode slug (e.g. `best-time-to-buy-and-sell-stock-ii`).
- Second command prints the AlgoMaster `problem_id` when the slug is on **AM-300**, or exits `1` with `not_on_am300:<slug>` when it is not on that sheet (LeetCode-only problems — skip step 4 marking).

### 2. Fetch latest AC code (browser, logged in on LeetCode)

On `https://leetcode.com/problemset/` (or any LeetCode page), run **one** `Runtime.evaluate` fetch:

```javascript
(async () => {
  const slug = "SLUG_HERE";
  const q1 = `query($slug: String!, $offset: Int!, $limit: Int!) { submissionList(offset: $offset, limit: $limit, questionSlug: $slug) { submissions { id statusDisplay } } }`;
  const q2 = `query($submissionId: Int!) { submissionDetails(submissionId: $submissionId) { code lang { name } } }`;
  const qTitle = `query($titleSlug: String!) { question(titleSlug: $titleSlug) { questionId title } }`;
  const title = (await (await fetch('/graphql',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:qTitle,variables:{titleSlug:slug}})})).json()).data.question.title;
  const subs = (await (await fetch('/graphql',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q1,variables:{slug,offset:0,limit:20}})})).json()).data.submissionList.submissions;
  const ac = subs.find(s => s.statusDisplay === 'Accepted');
  if (!ac) return { slug, error: 'no AC submission' };
  const det = (await (await fetch('/graphql',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q2,variables:{submissionId: parseInt(ac.id)}})})).json()).data.submissionDetails;
  return { slug, title, submissionId: ac.id, lang: det.lang.name, code: det.code };
})()
```

- If `no AC submission`: tell the user the problem is not solved on LeetCode yet; still update `02_DSA_Track.md` row as **Not solved yet** via `render_dsa_track.py` only — **do not** mark AlgoMaster complete.

### 3. Merge into export and write solution files

- Load `tracking/leetcode-submissions-export.json`.
- Replace or append the object for that `slug` in `submissions`.
- Run:

```bash
python3 scripts/import_leetcode_submissions.py
python3 scripts/fix_leetcode_java_solutions.py   # imports, ListNode, smoke mains
```

### 4. AlgoMaster — **required** for AM-300 problems

When step 1 returned a numeric `problem_id` (not `not_on_am300`):

1. On **algomaster.io** (any page), run **one** `Runtime.evaluate`:

```javascript
(async () => {
  const problemId = "PROBLEM_ID_HERE";
  const putUrl = `https://algomaster.io/api/v1/practice/dsa-patterns/${problemId}`;
  const put = await fetch(putUrl, {
    method: "PUT",
    credentials: "include",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ is_completed: true }),
  });
  const listRes = await fetch("https://algomaster.io/api/v1/practice/dsa-patterns", {
    credentials: "include",
  });
  const list = await listRes.json();
  const completed = list.filter((r) => r.is_completed).map((r) => String(r.problem_id));
  return {
    problemId,
    putStatus: put.status,
    putOk: put.ok,
    completed_count: completed.length,
    completed_problem_ids: completed,
  };
})()
```

2. Persist cache for `sync_progress.py`:

   - Write `tracking/algomaster-progress.json` with at least: `fetched_at` (today ISO date), `source`: `algomaster_api_authenticated_browser`, `endpoint`, `completed_count`, `completed_problem_ids` from the evaluate result.

3. If `putOk` is false or evaluate throws (not logged in): **stop and tell the user** to sign into AlgoMaster in the Cursor browser and retry step 4. Do **not** claim the import is finished until AM-300 marking succeeds or the problem is confirmed `not_on_am300`.

Skip this step only when `algomaster_catalog_lookup.py` exited with `not_on_am300`.

### 5. Revision hints, track, and progress

```bash
python3 scripts/build_deep_hints.py   # extend _HINTS for new slug if needed
python3 scripts/generate_revision_cards.py
python3 scripts/render_dsa_track.py
python3 scripts/sync_progress.py
```

### 6. Revision card quality

- After import, **read** `solutions/leetcode/<slug>/Solution.java` and add a full entry to `_HINTS` in `scripts/build_deep_hints.py` (fields: `problem_asks`, `how_your_solution`, `why_it_works`, `edge_cases`, `complexity`, `memory_hook`). Avoid acronyms; spell out patterns (e.g. “exclusive or”, “run-length encoding”).
- Re-run `python3 scripts/build_deep_hints.py` and `python3 scripts/generate_revision_cards.py` if you added or changed hints.

## Completion checklist (report to user)

| Check | AM-300 problem | LeetCode-only |
|-------|----------------|---------------|
| Solution in repo | yes | yes |
| Revision card | yes | yes |
| `02_DSA_Track.md` updated | yes | yes |
| AlgoMaster checkbox ticked | **yes** | n/a |

## Outputs

| Artifact | Path |
|----------|------|
| Solution | `solutions/leetcode/<slug>/Solution.java` |
| Metadata | `solutions/leetcode/<slug>/metadata.json` |
| Revision | `revision-cards/<slug>.md` |
| Track table | `job-prep/02_DSA_Track.md` |
| Progress | `tracking/am-300-progress.json` |
| AlgoMaster cache | `tracking/algomaster-progress.json` |

## Batch refresh (all AC)

Re-fetch all slugs in `tracking/leetcode-ac-slugs.json` via browser (same GraphQL loop as initial import), overwrite `tracking/leetcode-submissions-export.json`, then run the scripts in steps 3 and 5. AlgoMaster: refresh `algomaster-progress.json` from GET `/api/v1/practice/dsa-patterns` (do not bulk-PUT unless the user explicitly asks).