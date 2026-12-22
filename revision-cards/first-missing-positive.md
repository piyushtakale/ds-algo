# First Missing Positive (`first-missing-positive`)

**Difficulty:** Hard · **Pattern:** Presence marking in a boolean table · **Last revised:** 2026-12-22

## What the problem is asking

Find the smallest positive integer that does not appear in the given unsorted array. Aim for linear time and constant extra space beyond what you allocate.

## How your solution works

1. Allocate boolean array `arr` of length `n = nums.length`.
2. For each value in `nums`, if it is between 1 and n inclusive, set `arr[nums[i] - 1] = true`.
3. Scan indices `i` from 0; return `i + 1` for the first index where `arr[i]` is still false.
4. If every slot 1..n is marked present, return `n + 1`.

## Why this approach is correct

Only positives up to n matter for the answer inside `[1,n]`; larger numbers can be ignored for marking. Index `i` in the boolean table represents whether integer `i+1` occurred. The first gap in that table is the smallest missing positive.

## Edge cases and common mistakes

All numbers out of range force returning 1 when index 0 stays unmarked, or `n+1` when 1..n all appear. Zeros and negatives are skipped by the guard. Duplicates only need one mark.

## Time and space

Two linear passes over the input plus one over the boolean table: linear time in n. The boolean table is linear extra space (the problem allows this style of auxiliary array).

## If you forget the code in an interview

Only care about 1 through n—stamp index value-minus-one when you see a valid number, then walk for the first unstamped slot.

## Links

- [LeetCode problem](https://leetcode.com/problems/first-missing-positive/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/first-missing-positive?list=am-300)
- [Your submission in this repo](../solutions/leetcode/first-missing-positive/Solution.java)

