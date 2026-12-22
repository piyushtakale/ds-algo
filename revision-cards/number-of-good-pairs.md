# Number of Good Pairs (`number-of-good-pairs`)

**Difficulty:** Easy · **Pattern:** Frequency then combinations per value · **Last revised:** 2026-12-22

## What the problem is asking

Count pairs of indices (i, j) with i < j and `nums[i] == nums[j]`.

## How your solution works

1. Count occurrences of each integer in `nums` using `HashMap`.
2. Initialize `pairs` to 0.
3. For each frequency `n` in the map values, add `(n - 1) * n / 2` to `pairs`.
4. Return `pairs`.

## Why this approach is correct

For a value appearing n times, any two distinct indices form a good pair; there are n choose 2 such pairs. Summing across values counts all index pairs with matching values exactly once.

## Edge cases and common mistakes

All distinct numbers contribute zero pairs. One value repeated n times contributes the full combination count. Large frequencies need integer arithmetic within 32-bit limits on typical tests.

## Time and space

One pass to count plus one over distinct keys: linear time in array length. Map space linear in distinct values.

## If you forget the code in an interview

How many ways to pick two from a pile? Add that for every equal-value pile.

## Links

- [LeetCode problem](https://leetcode.com/problems/number-of-good-pairs/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/number-of-good-pairs?list=am-300)
- [Your submission in this repo](../solutions/leetcode/number-of-good-pairs/Solution.java)

