# Single Number (`single-number`)

**Difficulty:** Easy · **Pattern:** Bitwise exclusive-or cancellation · **Last revised:** 2026-12-22

## What the problem is asking

Every element appears twice except one. Find that single element using linear time and constant extra space.

## How your solution works

1. Initialize `op` to 0.
2. For each `n` in `nums`, update `op = op ^ n` (exclusive or on bits).
3. Return `op` after all values are folded in.

## Why this approach is correct

Exclusive or of a number with itself is zero, and zero is the identity for exclusive or. Pairs cancel completely, leaving only the bits of the unpaired value in `op`.

## Edge cases and common mistakes

A single-element array returns that element. Order of values does not matter because exclusive or is commutative. Negative numbers work through two's-complement bit patterns in Java.

## Time and space

One pass over the array: linear time. Only one accumulator variable: constant extra space.

## If you forget the code in an interview

Fold every number with exclusive or—doubles vanish, the loner remains.

## Links

- [LeetCode problem](https://leetcode.com/problems/single-number/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/single-number?list=am-300)
- [Your submission in this repo](../solutions/leetcode/single-number/Solution.java)

