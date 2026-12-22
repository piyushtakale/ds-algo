---
name: import-leetcode-solution
description: >-
  Import a solved LeetCode problem into ds-algo by title: fetch AC submission,
  save under solutions/leetcode/, write revision card, refresh 02_DSA_Track tables
  and progress. Use when the user names a LeetCode problem (e.g. "Best Time to
  Buy and Sell Stock II") or asks to archive/sync a solution.
---

# Import LeetCode solution (ds-algo)

Repeatable workflow for this repository when the user gives a **problem title string**.

## Preconditions

- User is signed into **leetcode.com** in the Cursor browser (session cookies).
- Repo root: `ds-algo`.

## Steps

### 1. Resolve slug

```bash
python3 scripts/import_problem_by_name.py "Best Time to Buy and Sell Stock II"
```

Use the printed slug (e.g. `best-time-to-buy-and-sell-stock-ii`).

### 2. Fetch latest AC code (browser, logged in)

On `https://leetcode.com/problemset/` (or any LeetCode page), run **one** `Runtime.evaluate` fetch:

```javascript
(async () => {
  const slug = "SLUG_HERE";
  const q1 = `query($slug: String!, $offset: Int!, $limit: Int!) { submissionList(offset: $offset, limit: $limit, questionSlug: $slug) { submissions { id statusDisplay } } }`;
  const q2 = `query($submissionId: Int!) { submissionDetails(submissionId: $submissionId) { code lang { name } } }`;
  const qTitle = `query($titleSlug: String!) { question(titleSlug: $titleSlug) { title } }`;
  const title = (await (await fetch('/graphql',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:qTitle,variables:{titleSlug:slug}})})).json()).data.question.title;
  const subs = (await (await fetch('/graphql',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q1,variables:{slug,offset:0,limit:20}})})).json()).data.submissionList.submissions;
  const ac = subs.find(s => s.statusDisplay === 'Accepted');
  if (!ac) return { slug, error: 'no AC submission' };
  const det = (await (await fetch('/graphql',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q2,variables:{submissionId: parseInt(ac.id)}})})).json()).data.submissionDetails;
  return { slug, title, submissionId: ac.id, lang: det.lang.name, code: det.code };
})()
```

- If `no AC submission`: tell the user the problem is not solved on LeetCode yet; still update `02_DSA_Track.md` row as **Not solved yet** via `render_dsa_track.py` only.

### 3. Merge into export and write files

- Load `tracking/leetcode-submissions-export.json`.
- Replace or append the object for that `slug` in `submissions`.
- Run:

```bash
python3 scripts/import_leetcode_submissions.py
python3 scripts/fix_leetcode_java_solutions.py   # imports, ListNode, smoke mains
python3 scripts/build_deep_hints.py   # extend _HINTS for new slug, then:
python3 scripts/generate_revision_cards.py
python3 scripts/render_dsa_track.py
python3 scripts/sync_progress.py
```

### 4. AlgoMaster (optional)

- If user is logged into algomaster.io, mark complete:  
  `PUT /api/v1/practice/dsa-patterns/{problem_id}` with body `{"is_completed":true}`  
  (`problem_id` matches `id` in `tracking/am-300-catalog.json`).
- Refresh `tracking/algomaster-progress.json` from GET `/api/v1/practice/dsa-patterns`.

### 5. Revision card quality

- After import, **read** `solutions/leetcode/<slug>/Solution.java` and add a full entry to `_HINTS` in `scripts/build_deep_hints.py` (fields: `problem_asks`, `how_your_solution`, `why_it_works`, `edge_cases`, `complexity`, `memory_hook`). Avoid acronyms; spell out patterns (e.g. “exclusive or”, “run-length encoding”).
- Run `python3 scripts/build_deep_hints.py` and `python3 scripts/generate_revision_cards.py`.

## Outputs

| Artifact | Path |
|----------|------|
| Solution | `solutions/leetcode/<slug>/Solution.java` |
| Metadata | `solutions/leetcode/<slug>/metadata.json` |
| Revision | `revision-cards/<slug>.md` |
| Track table | `job-prep/02_DSA_Track.md` |
| Progress | `tracking/am-300-progress.json` |

## Batch refresh (all AC)

Re-fetch all slugs in `tracking/leetcode-ac-slugs.json` via browser (same GraphQL loop as initial import), overwrite `tracking/leetcode-submissions-export.json`, then run the scripts in step 3.