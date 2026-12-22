# Number of Zero-Filled Subarrays (`number-of-zero-filled-subarrays`)

**Difficulty:** Medium · **Pattern:** Running extension of zero-ending segments · **Last revised:** 2026-12-22

## What the problem is asking

Count how many contiguous subarrays contain only the value zero.

## How your solution works

1. Initialize `total`, `local`, and `t` to 0.
2. Walk the array; when `nums[i] == 0`, increment `t` and add `t` to `local`.
3. When a nonzero appears, add `local` to `total`, reset `local` and `t` to 0.
4. After the loop, add remaining `local` to `total` and return `total`.

## Why this approach is correct

Inside a zero run of length t at position i, there are t subarrays ending at i (one for each start in the run). `local` accumulates those per-run contributions; flushing to `total` on breaks sums disjoint runs.

## Edge cases and common mistakes

No zeros yields 0. A single zero adds 1. Long zero blocks add triangular numbers 1+2+...+length via the incremental `t` and `local` update.

## Time and space

Single pass: linear time. Constant extra counters.

## If you forget the code in an interview

In a zero streak, each new zero starts new subarrays equal to streak length—sum triangle numbers per block.

## Links

- [LeetCode problem](https://leetcode.com/problems/number-of-zero-filled-subarrays/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/number-of-zero-filled-subarrays?list=am-300)
- [Your submission in this repo](../solutions/leetcode/number-of-zero-filled-subarrays/Solution.java)

