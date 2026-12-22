# Reverse Integer (`reverse-integer`)

**Difficulty:** Medium · **Pattern:** Digit peeling with overflow guard · **Last revised:** 2026-12-22

## What the problem is asking

Reverse the digits of a signed 32-bit integer. Return zero if the reversed value does not fit in 32-bit signed range.

## How your solution works

1. Use a `long` accumulator `y` initialized to zero.
2. While `x` is non-zero, set `y = y * 10 + (x % 10)` and integer-divide `x` by 10.
3. After the loop, compare `y` against `Integer.MAX_VALUE` and `Integer.MIN_VALUE`.
4. Return 0 when out of range; otherwise cast `y` to `int`.

## Why this approach is correct

Peeling digits from the right builds the reversed number in one pass. Using `long` for `y` lets you detect overflow after the fact without tricky per-step checks. Trailing zeros in the input become leading zeros in the math and naturally disappear in the reconstructed integer.

## Edge cases and common mistakes

Input zero ends the loop immediately and returns 0. Values near `Integer.MAX_VALUE` and `MIN_VALUE` must return 0 after reversal (for example 1534236469). Negative inputs work because `%` and `/` preserve sign in Java.

## Time and space

The number of iterations is proportional to the digit count of the absolute value—logarithmic in the magnitude of `x`. Only constant extra variables are used.

## If you forget the code in an interview

Pop digits into a wide buffer; if the buffer no longer fits a 32-bit int, answer zero.

## Links

- [LeetCode problem](https://leetcode.com/problems/reverse-integer/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/reverse-integer?list=am-300)
- [Your submission in this repo](../solutions/leetcode/reverse-integer/Solution.java)

