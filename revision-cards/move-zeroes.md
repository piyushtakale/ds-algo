# Move Zeroes (`move-zeroes`)

**Difficulty:** Easy · **Pattern:** Compact nonzeros forward preserving order · **Last revised:** 2026-12-22

## What the problem is asking

Move all zeros in an integer array to the end while keeping the relative order of non-zero elements in place.

## How your solution works

1. Keep write index `j` starting at 0.
2. Scan `i` across the array; when `nums[i] != 0`, if `i != j` copy value to `nums[j]` and set `nums[i] = 0`, then increment `j`.
3. Finish when `i` reaches the end—zeros are implicitly shifted backward by swaps/copies.

## Why this approach is correct

`j` marks the next slot that should hold the next nonzero in order. Writing nonzeros there and clearing old positions pushes zeros toward the tail without reordering nonzero values.

## Edge cases and common mistakes

Already-zero-heavy arrays still progress because `j` only advances on nonzero hits. All-nonzero array may skip writes when `i == j`. Trailing zeros need no extra work after compaction.

## Time and space

Single scan: linear time. In-place constant extra indices.

## If you forget the code in an interview

Sweep with a write finger—every nonzero hops forward, zeros bubble to the tail.

## Links

- [LeetCode problem](https://leetcode.com/problems/move-zeroes/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/move-zeroes?list=am-300)
- [Your submission in this repo](../solutions/leetcode/move-zeroes/Solution.java)

