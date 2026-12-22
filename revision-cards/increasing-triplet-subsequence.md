# Increasing Triplet Subsequence (`increasing-triplet-subsequence`)

**Difficulty:** Medium · **Pattern:** Greedy scan from the right with two thresholds · **Last revised:** 2026-12-22

## What the problem is asking

Return whether the array has three indices i < j < k with strictly increasing values.

## How your solution works

1. Track `max` and `max2` as doubles, both starting at negative infinity.
2. Scan from the last index down to 0.
3. If `nums[i] < max2`, return true immediately (found a third smaller element on the left).
4. Else if `nums[i] >= max`, set `max = nums[i]`; else if `nums[i] > max2`, set `max2 = nums[i]`.
5. If the scan finishes, return false.

## Why this approach is correct

From the right, `max` is the largest seen and `max2` is the best candidate for a middle element smaller than `max` but large among remaining rights. Any value left of both that is smaller than `max2` completes a triple with something between it and `max`.

## Edge cases and common mistakes

Duplicates can block strict increase—your comparisons use strict `<` at success and careful updates otherwise. Very short arrays fail naturally. Using doubles avoids integer sentinel edge cases on extreme values.

## Time and space

One backward pass: linear time. Constant extra variables.

## If you forget the code in an interview

Walk from the right keeping the best big pair—anything smaller than the middle partner on the left wins.

## Links

- [LeetCode problem](https://leetcode.com/problems/increasing-triplet-subsequence/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/increasing-triplet-subsequence?list=am-300)
- [Your submission in this repo](../solutions/leetcode/increasing-triplet-subsequence/Solution.java)

