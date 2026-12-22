# Reverse String (`reverse-string`)

**Difficulty:** — · **Pattern:** In-place two-pointer swap · **Last revised:** 2026-12-22

## What the problem is asking

Reverse a character array in place.

## How your solution works

1. Let `n` be `s.length`.
2. For `i` from 0 while `i < n / 2`, swap `s[i]` with `s[n - i - 1]` using temp char.
3. Stop at the midpoint.

## Why this approach is correct

Mirroring swaps from both ends progressively places every character in its mirrored final position without extra arrays.

## Edge cases and common mistakes

Odd length leaves the middle character untouched. Length 0 or 1 loops zero times. Works on any char values including spaces.

## Time and space

Half the array is swapped: linear time. In-place constant extra.

## If you forget the code in an interview

Swap ends and walk inward until pointers meet.

## Links

- [LeetCode problem](https://leetcode.com/problems/reverse-string/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/reverse-string?list=am-300)
- [Your submission in this repo](../solutions/leetcode/reverse-string/Solution.java)

