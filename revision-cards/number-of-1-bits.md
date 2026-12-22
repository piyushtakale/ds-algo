# Number of 1 Bits (`number-of-1-bits`)

**Difficulty:** Easy · **Pattern:** Count bits by repeated right shift · **Last revised:** 2026-12-22

## What the problem is asking

Count how many bits are set to one in the binary representation of a signed integer (hamming weight).

## How your solution works

1. Initialize `count` to 0.
2. While `n > 0`, increment `count` when `n % 2 != 0`, then unsigned-shift style divide by 2 via `n = n >> 1`.
3. Return `count`.

## Why this approach is correct

Examining the least significant bit each step counts ones; shifting right moves the next bit into that position. The loop stops once all meaningful bits are processed for nonnegative values.

## Edge cases and common mistakes

Negative inputs in Java use sign extension on right shift—the loop condition `n > 0` may not terminate as expected for negatives; typical LeetCode tests often use nonnegative interpretations or unsigned APIs. Zero returns 0 immediately.

## Time and space

Up to one step per bit of the value: constant for 32-bit bounded integers. Constant space.

## If you forget the code in an interview

Peel the last bit; add one when it is set; chop the number in half until nothing remains.

## Links

- [LeetCode problem](https://leetcode.com/problems/number-of-1-bits/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/number-of-1-bits?list=am-300)
- [Your submission in this repo](../solutions/leetcode/number-of-1-bits/Solution.java)

