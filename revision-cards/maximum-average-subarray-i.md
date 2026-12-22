# Maximum Average Subarray I (`maximum-average-subarray-i`)

**Difficulty:** Easy · **Pattern:** Fixed-size sliding window sum · **Last revised:** 2026-12-22

## What the problem is asking

Find the maximum average value among all contiguous subarrays of length k in an integer array.

## How your solution works

1. Sum the first k elements into `sum` and set `max` to `sum / k`.
2. For each index `i` starting at k, subtract `nums[i - k]` and add `nums[i]` to slide the window.
3. Update `max` when `sum / k` is larger.
4. Return `max` after processing all windows.

## Why this approach is correct

Every length-k window differs by removing one trailing element and adding one new element; tracking the running sum evaluates each window in constant time. Maximum average equals maximum sum divided by fixed k.

## Edge cases and common mistakes

When array length equals k, only one window is checked. Floating division avoids integer truncation in averages. Negative numbers still compare correctly in double.

## Time and space

One pass after initial window: linear time in n. Constant extra aside from a few doubles.

## If you forget the code in an interview

Keep a k-wide sum sliding—drop the left end, add the right end, track the best average.

## Links

- [LeetCode problem](https://leetcode.com/problems/maximum-average-subarray-i/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/maximum-average-subarray-i?list=am-300)
- [Your submission in this repo](../solutions/leetcode/maximum-average-subarray-i/Solution.java)

