# Revision cards

Short, **code-free** notes for fast revision. One file per LeetCode slug: `<slug>.md`.

**Current set:** 46 cards (matches `solutions/leetcode/`). Regenerate after importing solutions:

```bash
python3 scripts/build_deep_hints.py
python3 scripts/generate_revision_cards.py
```

Edit deep content in [`scripts/build_deep_hints.py`](../scripts/build_deep_hints.py) (`_HINTS`), then run the two commands above.

## Workflow

Use the project skill [import-leetcode-solution](../.cursor/skills/import-leetcode-solution/SKILL.md) when you say e.g. *"Best Time to Buy and Sell Stock II"* — the agent fetches your LeetCode AC code, stores it, and refreshes the card + DSA track table row.

Template: [`_template.md`](_template.md)