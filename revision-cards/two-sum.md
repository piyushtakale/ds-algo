# Two Sum (`two-sum`)

**Difficulty:** — · **Pattern:** Hash map complement lookup · **Last revised:** 2026-12-22

## What the problem is asking

Given an integer array and a target sum, return the indices of two distinct elements that add up to the target. You may assume exactly one valid pair exists and you may not reuse the same element twice.

## How your solution works

1. Create an empty `HashMap` from value to index.
2. Walk the array left to right with index `i`.
3. Before inserting `nums[i]`, check whether `target - nums[i]` is already a key; if yes, return the stored index and `i`.
4. Otherwise put `nums[i] -> i` into the map and continue.
5. If the loop finishes without a match, return `{0, 0}` (the problem normally guarantees a pair exists).

## Why this approach is correct

Each number is seen once. When you are at index `i`, the map holds every earlier value with its index. If a partner for `nums[i]` appeared earlier, its index is returned immediately, so you never need a nested scan. Storing after the check avoids pairing an element with itself at the same index.

## Edge cases and common mistakes

Duplicate values are fine because you only query the map before overwriting that value's index. Negative targets and negative array entries behave like any other integers. If the guarantee of one solution were removed, the final `{0, 0}` would be a weak fallback and should be revisited.

## Time and space

One pass over the array: linear time in the number of elements. The map may hold up to linear extra space in the worst case.

## If you forget the code in an interview

While scanning, ask: 'Have I already seen what I need to reach the target?' Store each value after you look for its complement.

## Links

- [LeetCode problem](https://leetcode.com/problems/two-sum/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/two-sum?list=am-300)
- [Your submission in this repo](../solutions/leetcode/two-sum/Solution.java)

