# Search in Rotated Sorted Array (`search-in-rotated-sorted-array`)

**Difficulty:** Medium · **Pattern:** Binary search on a rotated sorted array · **Last revised:** 2026-12-22

## What the problem is asking

Search a target value in an array that was sorted ascending and then rotated at an unknown pivot. Return the index or -1 if absent.

## How your solution works

1. Initialize `left`, `right`, and a flag `saral` that becomes true when `nums[left] < nums[right]` (fully sorted segment).
2. Each iteration checks `left` and `right` endpoints for the target, then computes `mid`.
3. When `saral` is false (rotation visible), decide which half is sorted by comparing `nums[mid]` to `nums[left]`, and narrow search to the half that can still contain the target.
4. When `saral` is true, run standard binary search: go right if target is greater than `nums[mid]`, else go left.
5. Return -1 if the loop ends without a hit.

## Why this approach is correct

In a rotated array, at least one of the halves `[left,mid]` or `[mid,right]` is sorted. Knowing which side is sorted lets you test whether the target lies inside that contiguous sorted range and discard the other side. When endpoints already show global sorted order, ordinary binary search is safe.

## Edge cases and common mistakes

Check endpoints before mid to catch targets on borders. The `saral` flag assumes once `nums[left] < nums[right]` the segment is sorted—valid while your shrink logic keeps that property. Duplicate values are not in the base problem but would complicate sorted-half detection.

## Time and space

Each step halves the search range: logarithmic time in array length. Constant extra variables only.

## If you forget the code in an interview

Find the sorted half each step; throw away the side that cannot still hold the target, or switch to plain binary search when both ends look ordered.

## Links

- [LeetCode problem](https://leetcode.com/problems/search-in-rotated-sorted-array/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/search-in-rotated-sorted-array?list=am-300)
- [Your submission in this repo](../solutions/leetcode/search-in-rotated-sorted-array/Solution.java)

