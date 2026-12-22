# Majority Element (`majority-element`)

**Difficulty:** Easy · **Pattern:** Boyer-Moore majority voting · **Last revised:** 2026-12-22

## What the problem is asking

Find the element that appears more than half the time in the array. You may assume it always exists.

## How your solution works

1. Initialize candidate `a = nums[0]` and `count = 1`.
2. For each later value, increment count when it matches `a`, otherwise decrement.
3. When count hits zero, switch candidate to the current value and reset count to 1.
4. Return `a` after the scan.

## Why this approach is correct

The true majority outvotes all others combined; pairing different values cancels votes without eliminating the majority candidate in the end. The final surviving candidate is the majority when one is guaranteed.

## Edge cases and common mistakes

Without the majority guarantee you would need a verification pass—here you skip that. All-same array never resets candidate. The algorithm uses constant memory regardless of distinct values.

## Time and space

One linear scan. Constant extra space.

## If you forget the code in an interview

Hold a champion and a balance—different numbers cancel; empty balance picks a new champion.

## Links

- [LeetCode problem](https://leetcode.com/problems/majority-element/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/majority-element?list=am-300)
- [Your submission in this repo](../solutions/leetcode/majority-element/Solution.java)

