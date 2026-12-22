# Kth Largest Element in an Array (`kth-largest-element-in-an-array`)

**Difficulty:** Medium · **Pattern:** Size-k minimum priority heap · **Last revised:** 2026-12-22

## What the problem is asking

Return the kth largest element in an unsorted array (not the kth distinct, but kth in sorted descending order).

## How your solution works

1. In `findKthLargest`, build array `heap` holding the first k elements from `arr`.
2. Heapify upward after each insert by swapping while parent is greater than child (so the root holds the smallest among the k stored values).
3. For each remaining element, if it exceeds `heap[0]`, replace the root and `adjustDown` to restore heap order.
4. `adjustDown` compares children of a parent and swaps with the smaller child when needed, recursing while children exist.
5. Return `heap[0]`—the smallest in the top-k set, which is the kth largest overall.
(Your file exposes this logic as static methods inside `Solution`.)

## Why this approach is correct

Keeping only k elements in a min-ordered heap means the root is always the weakest among the current k largest seen. Any larger newcomer evicts that weakest. After processing all numbers, the root is exactly the kth largest.

## Edge cases and common mistakes

k equals array length leaves the minimum of the whole array at the root. Duplicate values are allowed—heap compares raw integers. Ensure k is at most n when building the initial heap.

## Time and space

Roughly n times logarithmic k for heap maintenance. The heap array uses linear-in-k extra space.

## If you forget the code in an interview

Guard the k biggest with a min-at-top heap—anything bigger kicks out the heap's smallest guardian.

## Links

- [LeetCode problem](https://leetcode.com/problems/kth-largest-element-in-an-array/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/kth-largest-element-in-an-array?list=am-300)
- [Your submission in this repo](../solutions/leetcode/kth-largest-element-in-an-array/Solution.java)

