# Range Sum Query - Immutable (`range-sum-query-immutable`)

**Difficulty:** Easy · **Pattern:** Prefix sums for constant-time range queries · **Last revised:** 2026-12-22

## What the problem is asking

Design a structure on an integer array that can return the sum of elements between indices left and right inclusive, many times quickly.

## How your solution works

1. In the constructor, allocate `sums` and walk the input accumulating `sum`.
2. After adding each `nums[i]`, store the running total into `sums[i]`.
3. In `sumRange(left, right)`, if `left >= 1`, return `sums[right] - sums[left - 1]`.
4. Otherwise return `sums[right]` directly (range starts at zero).

## Why this approach is correct

`sums[i]` holds sum from index 0 through i inclusive, so subtracting the prefix before `left` removes everything left of the range. Storing prefix totals once makes every query a subtraction.

## Edge cases and common mistakes

Single-element arrays set `sums[0]` to that element. Query with `left == right` returns that element via either branch. Left zero branch avoids subtracting a nonexistent `left-1`.

## Time and space

Constructor is linear in array size; each query is constant time. The prefix array uses linear extra space.

## If you forget the code in an interview

Precompute running totals—answer a range by subtracting the prefix just before the left index.

## Links

- [LeetCode problem](https://leetcode.com/problems/range-sum-query-immutable/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/range-sum-query-immutable?list=am-300)
- [Your submission in this repo](../solutions/leetcode/range-sum-query-immutable/Solution.java)

