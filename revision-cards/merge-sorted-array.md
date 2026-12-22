# Merge Sorted Array (`merge-sorted-array`)

**Difficulty:** Easy · **Pattern:** Merge from the rear to avoid overwrite · **Last revised:** 2026-12-22

## What the problem is asking

Merge two sorted arrays where the first array has room at the end for the second. The first m elements are data; the rest is buffer. Do this in place.

## How your solution works

1. Set `i = m - 1`, `j = n - 1`, and write index `k = m + n - 1`.
2. While `j >= 0`, compare `nums1[i]` and `nums2[j]` when `i >= 0`.
3. Place the larger at `nums1[k--]` and decrement the pointer it came from.
4. When `i` is exhausted, your loop still copies remaining `nums2` elements because the branch always takes from `nums2` when `nums1[i]` is unavailable.
5. Stop when `j` is negative—leftover `nums1` pieces are already in place.

## Why this approach is correct

Filling from the back never destroys an unmerged value in the original m slots because you only write into positions not yet finalized. This is the standard safe in-place merge for inputs with trailing space.

## Edge cases and common mistakes

When all elements of `nums2` are smaller, you still copy them all from the back. When `n == 0`, the loop never runs. If `m == 0`, only `nums2` copies—ensure `i >= 0` guard behaves.

## Time and space

Each element moves at most once: linear in m plus n. In-place aside from pointers.

## If you forget the code in an interview

Largest tail first at index k—walk backward so you never stomp an unmoved value in the front array.

## Links

- [LeetCode problem](https://leetcode.com/problems/merge-sorted-array/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/merge-sorted-array?list=am-300)
- [Your submission in this repo](../solutions/leetcode/merge-sorted-array/Solution.java)

