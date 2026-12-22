# Longest Substring Without Repeating Characters (`longest-substring-without-repeating-characters`)

**Difficulty:** Medium · **Pattern:** Sliding window with last-seen positions · **Last revised:** 2026-12-22

## What the problem is asking

Find the length of the longest contiguous substring of a given string that contains no repeated character.

## How your solution works

1. Return 0 for an empty string; your code also treats an all-whitespace string as length 1 via `trim`.
2. Keep `arr[128]` initialized to -1, storing the last index of each character code.
3. Scan with index `i` and window start `start`; for character `c`, if `arr[c]` is inside the current window (`>= start`), move `start` to `arr[c] + 1`.
4. Record `arr[c] = i` and update `len` with `max(len, i - start + 1)`.
5. Return `len` after the scan.

## Why this approach is correct

The window `[start, i]` always excludes prior occurrences of the current character by jumping `start` just past the old index. Updating the maximum window length at every step captures the best valid substring ending at each position. The array of last indices gives constant-time duplicate detection.

## Edge cases and common mistakes

Your whitespace shortcut returns 1 for strings that trim to empty even when the raw string has characters—know that quirk if inputs are only spaces. Repeated characters far apart should not shrink the window incorrectly because you only react when the old index lies inside the window.

## Time and space

A single left-to-right scan: linear time in string length. The auxiliary array of 128 integers is constant extra space.

## If you forget the code in an interview

Last-seen index per character; if that index is still inside the window, jump the left border to one past it.

## Links

- [LeetCode problem](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/longest-substring-without-repeating-characters?list=am-300)
- [Your submission in this repo](../solutions/leetcode/longest-substring-without-repeating-characters/Solution.java)

