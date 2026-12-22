# Product of Array Except Self (`product-of-array-except-self`)

**Difficulty:** Medium · **Pattern:** Prefix and suffix products without division · **Last revised:** 2026-12-22

## What the problem is asking

Return an array where each position holds the product of all input numbers except the number at that index. Do it without division and in linear time.

## How your solution works

1. Allocate `arr` and walk left to right, storing running product of everything left of `i` into `arr[i]` while updating `product`.
2. Reset `product` to 1 and walk right to left, multiplying `arr[i]` by the running product of everything to the right while updating `product`.
3. Return `arr`.

## Why this approach is correct

After the left pass, each slot holds the product of all earlier elements. The right pass folds in products of later elements, so each index ends with product of all values except itself—no division needed.

## Edge cases and common mistakes

Zeros cause partial products to become zero where expected. Single-element array returns one slot with product 1 (empty product). Multiple zeros zero out many positions simultaneously via the sweeps.

## Time and space

Two linear passes: linear time in array length. Output array is required; aside from that, only one running product variable.

## If you forget the code in an interview

Left pass loads left-side product; right pass multiplies right-side product—division never appears.

## Links

- [LeetCode problem](https://leetcode.com/problems/product-of-array-except-self/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/product-of-array-except-self?list=am-300)
- [Your submission in this repo](../solutions/leetcode/product-of-array-except-self/Solution.java)

