# Reverse Bits (`reverse-bits`)

**Difficulty:** Easy · **Pattern:** Bit-by-bit reversal loop · **Last revised:** 2026-12-22

## What the problem is asking

Reverse the bits of a given 32-bit unsigned integer and return the result as a signed 32-bit integer with leading zeros in the input ignored in representation.

## How your solution works

1. Initialize `reverse` to 0 and `m` to `Integer.MAX_VALUE`.
2. While `m > 0`, left-shift `reverse`, copy the least significant bit of `n` into `reverse` when `n % 2 != 0`, then right-shift both `n` and `m`.
3. After the loop, return `reverse << 1`.

## Why this approach is correct

Each iteration pulls one bit off the right of `n` and appends it to the left of `reverse`, gradually mirroring the bit order. The loop bound tied to `Integer.MAX_VALUE` attempts to process a fixed number of bit positions before the final left shift.

## Edge cases and common mistakes

Inputs with many leading zeros still depend on how many iterations run—compare against expected 32-bit reversal on samples. The trailing `<< 1` is specific to your implementation; mentally test against known examples like reversing 43261596.

## Time and space

Bounded bit iterations: constant time for fixed 32-bit width. Constant extra variables.

## If you forget the code in an interview

Shift answer left, steal n's last bit, shift n right—your version finishes with one extra left shift.

## Links

- [LeetCode problem](https://leetcode.com/problems/reverse-bits/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/reverse-bits?list=am-300)
- [Your submission in this repo](../solutions/leetcode/reverse-bits/Solution.java)

