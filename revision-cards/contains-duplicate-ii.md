# Contains Duplicate II (`contains-duplicate-ii`)

**Difficulty:** Easy · **Pattern:** Sliding hash set window of size k · **Last revised:** 2026-12-22

## What the problem is asking

Return whether there are two distinct indices i and j such that `nums[i] == nums[j]` and `abs(i - j) <= k`.

## How your solution works

1. Create `HashSet` and scan the first `min(k+1, n)` elements; return true immediately if a value is already in the set; add each value.
2. For each index `i` from `k+1` to `n-1`, remove `nums[i - k - 1]` (the element leaving the window).
3. If `nums[i]` is already in the set, return true; otherwise add it.
4. Return false if no duplicate within distance is found.

## Why this approach is correct

The set always holds values whose indices lie in the last k positions ending at the current index. Duplicate detection inside the set means two equal values appeared within window size k. Removing the sliding left border maintains that invariant.

## Edge cases and common mistakes

When `k` is 0 the initial window is just index 0—no pair is allowed unless you treat distance zero specially (problem usually requires distinct indices). If `k` exceeds n, the first loop still caps at n. Removing before checking keeps window width correct.

## Time and space

Each index added and removed once: linear time. Set holds at most k plus one values: linear extra space in k.

## If you forget the code in an interview

Rolling set of the last k indices—duplicate inside means close enough neighbors.

## Links

- [LeetCode problem](https://leetcode.com/problems/contains-duplicate-ii/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/contains-duplicate-ii?list=am-300)
- [Your submission in this repo](../solutions/leetcode/contains-duplicate-ii/Solution.java)

