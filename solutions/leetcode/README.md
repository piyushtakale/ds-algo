# LeetCode solutions (local mirror)

Accepted submissions copied from your LeetCode account.

```
solutions/leetcode/<slug>/
  Solution.java      # your submission + local compile/run support
  metadata.json      # title, lang, submission id
```

## Why extra code appears in `Solution.java`

LeetCode injects types and imports on the website. Files here include a marked block:

`// ----- Local compile/run support (not part of LeetCode submission) -----`

That block may add:

- `import` statements (for example `java.util.*`)
- `ListNode` for linked-list problems
- A LeetCode-shaped method name (for example `kthLargest` instead of a static helper)
- A small `main` smoke test on selected problems
- A `Solution` runner wrapper for `MyHashMap` / `NumArray` submissions

Your algorithm logic below the header is unchanged from the imported submission.

## Compile all

```bash
cd solutions/leetcode
./compile-all.sh
```

Each problem compiles in its own folder (one `Solution` class per directory).

## Run a smoke test

```bash
cd solutions/leetcode/two-sum
javac Solution.java && java Solution
```

Problems with a `main` method print a small expected-value check.

Refresh imports from the browser: see [import-leetcode-solution skill](../../.cursor/skills/import-leetcode-solution/SKILL.md), then:

`python3 scripts/fix_leetcode_java_solutions.py`