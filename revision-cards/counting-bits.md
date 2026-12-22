# Counting Bits (`counting-bits`)

**Difficulty:** Easy · **Pattern:** Dynamic buildup of popcounts · **Last revised:** 2026-12-22

## What the problem is asking

For every number from 0 through n inclusive, return how many ones appear in its binary representation.

## How your solution works

1. Allocate `counts` of size `n + 1`.
2. For `i` from 1 to n, if `i` is odd set `counts[i] = 1`.
3. Always add `counts[i >> 1]` (the count for i with last bit removed).
4. Return `counts`.

## Why this approach is correct

Removing the least significant bit (`i >> 1`) leaves a smaller number whose count is already known. Adding one when `i` is odd accounts for the trailing one bit. This builds all answers from prior answers.

## Edge cases and common mistakes

`counts[0]` stays 0 by default. Powers of two pick up counts from their half. Large n still fills iteratively without recomputing bits from scratch each time.

## Time and space

Single loop to n: linear time in n. Output array is linear space.

## If you forget the code in an interview

Bits in i equals bits in i-without-last-bit plus whether i is odd.

## Links

- [LeetCode problem](https://leetcode.com/problems/counting-bits/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/counting-bits?list=am-300)
- [Your submission in this repo](../solutions/leetcode/counting-bits/Solution.java)

