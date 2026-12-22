# Is Subsequence (`is-subsequence`)

**Difficulty:** Easy · **Pattern:** Greedy match scan through t · **Last revised:** 2026-12-22

## What the problem is asking

Given strings s and t, check whether s is a subsequence of t (characters of s appear in t in order, not necessarily contiguous).

## How your solution works

1. Set `i` for s at 0, loop `j` across t while `j < t.length()` and `i < s.length()`.
2. When `t.charAt(j) == s.charAt(i)`, increment `i`.
3. After the loop, return whether `i == s.length()` (all of s matched).

## Why this approach is correct

Greedy earliest matching of each s character preserves feasibility for later characters—skipping a match never helps. Reaching the end of s proves an ordered embedding in t.

## Edge cases and common mistakes

Empty s should return true immediately—`i` starts at 0 and length 0 passes. s longer than t fails. Duplicate letters must match in order across t.

## Time and space

Single scan of t: linear time in t length. Constant extra indices.

## If you forget the code in an interview

March through t; whenever it equals the next needed letter of s, advance s's cursor—success means s ran out.

## Links

- [LeetCode problem](https://leetcode.com/problems/is-subsequence/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/is-subsequence?list=am-300)
- [Your submission in this repo](../solutions/leetcode/is-subsequence/Solution.java)

