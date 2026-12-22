# Longest Common Prefix (`longest-common-prefix`)

**Difficulty:** Easy · **Pattern:** Sort strings then compare ends · **Last revised:** 2026-12-22

## What the problem is asking

Given an array of strings, return the longest prefix string shared by all of them. Return an empty string if none exists.

## How your solution works

1. Sort the input array `strs` lexicographically.
2. Take `first = strs[0]` and `last = strs[strs.length - 1]` after sorting.
3. Walk index `i` through characters of `first`, comparing `first.charAt(i)` to `last.charAt(i)`.
4. On mismatch, return the prefix collected so far in `answer`.
5. If all characters of `first` match up to its length, return the full `answer`.

## Why this approach is correct

After sorting, any common prefix of the entire set must appear at the start of both the smallest and largest strings in sorted order. Comparing only those two strings character by character is enough; the middle strings cannot introduce a longer shared prefix than what those extremes share.

## Edge cases and common mistakes

A single-string array compares `first` and `last` as the same word—returns the whole word. Empty string in the array causes early mismatch at index 0. When `first` is shorter than mismatch point on `last`, the loop bound is `first.length()` which is correct.

## Time and space

Sorting dominates: roughly n log n string comparisons times average length. The scan afterward is linear in the shortest of the two extreme strings. Extra space is linear in the prefix builder in the worst case.

## If you forget the code in an interview

Sort, then only fight the first and last strings character by character—the extremes squeeze the common prefix.

## Links

- [LeetCode problem](https://leetcode.com/problems/longest-common-prefix/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/longest-common-prefix?list=am-300)
- [Your submission in this repo](../solutions/leetcode/longest-common-prefix/Solution.java)

