# Remove All Adjacent Duplicates In String (`remove-all-adjacent-duplicates-in-string`)

**Difficulty:** Easy · **Pattern:** Character stack for pair cancellation · **Last revised:** 2026-12-22

## What the problem is asking

Repeatedly remove adjacent duplicate characters until none remain, returning the final string.

## How your solution works

1. Use char array `stack` with index `pointer` starting at -1.
2. For each character `c`, if stack empty push it.
3. If `c` equals `stack[pointer]`, pop by decrementing `pointer` (remove duplicate pair).
4. Else push `c`.
5. Build string from stack contents if any remain, otherwise return empty string.

## Why this approach is correct

The stack holds the fully reduced prefix; identical neighbors collapse immediately, mimicking repeated scans in one pass. Order of survivors matches left-to-right processing.

## Edge cases and common mistakes

All characters cancelling yields empty string. Single character survives on stack. Cascading removals like `abbaca` are handled as new neighbors meet after pop.

## Time and space

Each character pushed and popped at most once: linear time. Stack array linear in string length.

## If you forget the code in an interview

Stack the string—if the top matches the newcomer, erase both; else keep going.

## Links

- [LeetCode problem](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/remove-all-adjacent-duplicates-in-string?list=am-300)
- [Your submission in this repo](../solutions/leetcode/remove-all-adjacent-duplicates-in-string/Solution.java)

