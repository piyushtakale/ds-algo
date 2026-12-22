# Rotate Array (`rotate-array`)

**Difficulty:** Medium · **Pattern:** Cyclic swaps by jump steps · **Last revised:** 2026-12-22

## What the problem is asking

Rotate an integer array to the right by k steps in place, where k may be larger than the length.

## How your solution works

1. Set `n = nums.length` and `k = k % n`; return early if `k == 0`.
2. If `k * 2 == n`, swap mirrored pairs in a simple loop for the half-rotation special case.
3. Otherwise perform `n - 1` swaps following positions: start index `s`, repeatedly swap `nums[s]` with `nums[r]` where `r = (i + k) % n`.
4. When `r` returns to `s`, increment `s` and continue the cycle from the next start.
5. Stop after `n - 1` swaps, which rotates all elements.

## Why this approach is correct

Each swap moves an element toward its final rotated position along a cycle of step size k modulo n. Handling the `k == n/2` case separately avoids broken cycles when two swaps would exchange only two elements repeatedly.

## Edge cases and common mistakes

Reducing k modulo n prevents useless full spins. When k is half of n, your dedicated pairwise loop finishes the rotation. Starting new cycles from `s++` covers multiple disjoint cycles in the array.

## Time and space

Each index participates in constant swaps overall: linear time. In-place with a few indices.

## If you forget the code in an interview

Jump k slots mod n swapping into place; when a cycle closes, start the next untouched index—special-case half-turn.

## Links

- [LeetCode problem](https://leetcode.com/problems/rotate-array/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/rotate-array?list=am-300)
- [Your submission in this repo](../solutions/leetcode/rotate-array/Solution.java)

