#!/usr/bin/env python3
"""Build tracking/revision-hints.json for all imported LeetCode solutions."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SOLUTIONS = REPO / "solutions" / "leetcode"
OUT = REPO / "tracking" / "revision-hints.json"

SLUG_META: dict[str, dict[str, str]] = {
    "two-sum": {"pattern": "Hashing", "algorithm": "HashMap complement lookup", "complexity": "O(n) / O(n)"},
    "add-two-numbers": {"pattern": "Linked list", "algorithm": "Digit-by-digit add with carry", "complexity": "O(n) / O(1)"},
    "longest-substring-without-repeating-characters": {"pattern": "Sliding window", "algorithm": "Expand/shrink with last-index map", "complexity": "O(n) / O(alphabet)"},
    "zigzag-conversion": {"pattern": "Simulation", "algorithm": "Row buckets or math index formula", "complexity": "O(n) / O(n)"},
    "reverse-integer": {"pattern": "Math", "algorithm": "Pop digits, check overflow", "complexity": "O(log n) / O(1)"},
    "palindrome-number": {"pattern": "Math / two pointers", "algorithm": "Reverse half or stringify two pointers", "complexity": "O(log n) / O(1)"},
    "container-with-most-water": {"pattern": "Two pointers", "algorithm": "Greedy move shorter line inward", "complexity": "O(n) / O(1)"},
    "longest-common-prefix": {"pattern": "Strings", "algorithm": "Vertical scan or sort+compare ends", "complexity": "O(n·m) / O(1)"},
    "valid-parentheses": {"pattern": "Stack", "algorithm": "Push opens, pop on matching close", "complexity": "O(n) / O(n)"},
    "remove-duplicates-from-sorted-array": {"pattern": "Two pointers", "algorithm": "Slow write pointer for unique values", "complexity": "O(n) / O(1)"},
    "search-in-rotated-sorted-array": {"pattern": "Binary search", "algorithm": "Find sorted half, discard other", "complexity": "O(log n) / O(1)"},
    "count-and-say": {"pattern": "Strings", "algorithm": "RLE generate each row", "complexity": "O(n·len) / O(len)"},
    "first-missing-positive": {"pattern": "Index marking", "algorithm": "Cyclic place i at index i−1", "complexity": "O(n) / O(1)"},
    "group-anagrams": {"pattern": "Hashing", "algorithm": "Frequency or sorted key buckets", "complexity": "O(n·k) / O(n·k)"},
    "merge-intervals": {"pattern": "Intervals", "algorithm": "Sort by start, merge overlaps", "complexity": "O(n log n) / O(n)"},
    "search-a-2d-matrix": {"pattern": "Binary search", "algorithm": "Treat as 1D sorted or corner elimination", "complexity": "O(log mn) / O(1)"},
    "merge-sorted-array": {"pattern": "Two pointers", "algorithm": "Fill from end to avoid overwrite", "complexity": "O(m+n) / O(1)"},
    "best-time-to-buy-and-sell-stock": {"pattern": "Greedy", "algorithm": "Min price so far, max profit", "complexity": "O(n) / O(1)"},
    "best-time-to-buy-and-sell-stock-ii": {"pattern": "Greedy", "algorithm": "Sum positive day deltas", "complexity": "O(n) / O(1)"},
    "valid-palindrome": {"pattern": "Two pointers", "algorithm": "Skip non-alnum, compare ends", "complexity": "O(n) / O(1)"},
    "single-number": {"pattern": "Bit manipulation", "algorithm": "XOR all numbers", "complexity": "O(n) / O(1)"},
    "reverse-words-in-a-string": {"pattern": "Strings", "algorithm": "Trim, split, reverse list or two-pass", "complexity": "O(n) / O(n)"},
    "intersection-of-two-linked-lists": {"pattern": "Linked list", "algorithm": "Align lengths or A+B switch", "complexity": "O(m+n) / O(1)"},
    "majority-element": {"pattern": "Boyer-Moore", "algorithm": "Cancel different votes", "complexity": "O(n) / O(1)"},
    "rotate-array": {"pattern": "Arrays", "algorithm": "Triple reverse", "complexity": "O(n) / O(1)"},
    "reverse-bits": {"pattern": "Bit manipulation", "algorithm": "Shift result, pull bits", "complexity": "O(1) / O(1)"},
    "number-of-1-bits": {"pattern": "Bit manipulation", "algorithm": "n &= n-1 count", "complexity": "O(bits) / O(1)"},
    "isomorphic-strings": {"pattern": "Hashing", "algorithm": "Two-way char mapping", "complexity": "O(n) / O(alphabet)"},
    "kth-largest-element-in-an-array": {"pattern": "Heap", "algorithm": "Size-k min heap or quickselect", "complexity": "O(n log k) / O(k)"},
    "contains-duplicate-ii": {"pattern": "Hashing + window", "algorithm": "Map value→index, check distance", "complexity": "O(n) / O(n)"},
    "product-of-array-except-self": {"pattern": "Prefix/postfix", "algorithm": "Running left then right products", "complexity": "O(n) / O(1) extra"},
    "move-zeroes": {"pattern": "Two pointers", "algorithm": "Write non-zero, fill zeros", "complexity": "O(n) / O(1)"},
    "find-the-duplicate-number": {"pattern": "Floyd cycle", "algorithm": "Treat array as linked list cycle", "complexity": "O(n) / O(1)"},
    "range-sum-query-immutable": {"pattern": "Prefix sum", "algorithm": "Prefix[i]=sum[0..i-1]", "complexity": "build O(n), query O(1)"},
    "increasing-triplet-subsequence": {"pattern": "Greedy", "algorithm": "Track best first and second small", "complexity": "O(n) / O(1)"},
    "counting-bits": {"pattern": "DP / bits", "algorithm": "dp[i]=dp[i>>1]+(i&1)", "complexity": "O(n) / O(n)"},
    "reverse-string": {"pattern": "Two pointers", "algorithm": "Swap ends moving inward", "complexity": "O(n) / O(1)"},
    "ransom-note": {"pattern": "Hashing", "algorithm": "Count magazine letters, subtract note", "complexity": "O(m+n) / O(1)"},
    "is-subsequence": {"pattern": "Two pointers", "algorithm": "Match chars of t in s order", "complexity": "O(n) / O(1)"},
    "maximum-average-subarray-i": {"pattern": "Fixed sliding window", "algorithm": "Sum window size k, track max", "complexity": "O(n) / O(1)"},
    "design-hashmap": {"pattern": "Design", "algorithm": "Array of buckets + chaining", "complexity": "O(1) avg ops"},
    "middle-of-the-linked-list": {"pattern": "Linked list", "algorithm": "Slow/fast pointers", "complexity": "O(n) / O(1)"},
    "remove-all-adjacent-duplicates-in-string": {"pattern": "Stack", "algorithm": "Push chars, pop on duplicate top", "complexity": "O(n) / O(n)"},
    "maximum-number-of-balloons": {"pattern": "Hashing", "algorithm": "Count chars, limit by 'o'/'l'", "complexity": "O(n) / O(1)"},
    "number-of-good-pairs": {"pattern": "Hashing", "algorithm": "Count freq, pairs = n(n-1)/2", "complexity": "O(n) / O(n)"},
    "number-of-zero-filled-subarrays": {"pattern": "Math / subarrays", "algorithm": "Run length of zeros → k(k+1)/2", "complexity": "O(n) / O(1)"},
}


def title_from_slug(slug: str) -> str:
    return slug.replace("-", " ").title()


def main() -> int:
    hints: dict[str, dict[str, str]] = {}
    for meta_path in sorted(SOLUTIONS.glob("*/metadata.json")):
        slug = meta_path.parent.name
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        title = meta.get("title") or title_from_slug(slug)
        base = SLUG_META.get(slug, {"pattern": "DSA", "algorithm": "See Solution.java", "complexity": "—"})
        hints[slug] = {
            "pattern": base["pattern"],
            "one_liner": f"{title} — solved approach in repo.",
            "algorithm": base["algorithm"],
            "key_idea": base["algorithm"],
            "complexity": base.get("complexity", "—"),
            "pitfalls": "Re-check edge cases and off-by-one indices.",
            "forget": f"Open `solutions/leetcode/{slug}/Solution.java` mentally as: {base['algorithm']}.",
        }
    print(
        "bootstrap_revision_hints is deprecated; run scripts/build_deep_hints.py instead",
        file=__import__("sys").stderr,
    )
    return 0
    OUT.write_text(json.dumps(hints, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(hints)} hints to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())