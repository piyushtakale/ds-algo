# Palindrome Number (`palindrome-number`)

**Difficulty:** Easy · **Pattern:** Full digit reversal comparison · **Last revised:** 2026-12-22

## What the problem is asking

Decide whether an integer reads the same forward and backward without converting it to a string.

## How your solution works

1. Immediately return false for negative `x`.
2. Copy `x` into `temp` and build `palin` by repeatedly `palin = palin * 10 + temp % 10` with `temp /= 10`.
3. Return whether `x == palin` after all digits are reversed.

## Why this approach is correct

Reconstructing the entire reversed number and comparing to the original is a direct test of palindrome property for decimal representation. Negative numbers are excluded because the minus sign breaks symmetry.

## Edge cases and common mistakes

Single-digit numbers reverse to themselves. Numbers ending in zero (except 0 itself) cannot be palindromes when reversed without leading zeros—your full reversal handles that. Zero should return true.

## Time and space

Time scales with the number of digits—logarithmic in `x`. Space is constant aside from a few integers.

## If you forget the code in an interview

Reverse every digit into a second integer; palindrome means original equals reversed.

## Links

- [LeetCode problem](https://leetcode.com/problems/palindrome-number/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/palindrome-number?list=am-300)
- [Your submission in this repo](../solutions/leetcode/palindrome-number/Solution.java)

