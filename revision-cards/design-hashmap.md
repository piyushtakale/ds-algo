# Design HashMap (`design-hashmap`)

**Difficulty:** Easy · **Pattern:** Direct-address table keyed by integer · **Last revised:** 2026-12-22

## What the problem is asking

Implement a hash map supporting put, get, and remove for integer keys and values with constraints suitable for LeetCode's simplified version.

## How your solution works

1. `MyHashMap` allocates parallel `keys` and `values` arrays of length 10_000_000, initialized to -1.
2. `put` writes `keys[key] = key` and `values[key] = value`, using the key itself as the array index.
3. `get` returns `values[key]`.
4. `remove` sets both `keys[key]` and `values[key]` back to -1.

## Why this approach is correct

Keys are nonnegative and bounded in the puzzle, so direct indexing simulates a perfect hash with constant-time operations. Separating keys array is redundant but mirrors storage of occupancy via -1 sentinel in your fields.

## Edge cases and common mistakes

Getting a missing key returns -1—which is also a valid stored value in some tests; this matches LeetCode's simplified contract. Removes must reset both arrays to mark emptiness. Memory is huge due to fixed array size—acceptable for the exercise size limits.

## Time and space

Each operation touches one array slot: constant time. Space is linear in the chosen maximum key span (very large fixed allocation).

## If you forget the code in an interview

When keys are small integers, the array index is the bucket—put writes there, get reads there, remove paints -1.

## Links

- [LeetCode problem](https://leetcode.com/problems/design-hashmap/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/design-hashmap?list=am-300)
- [Your submission in this repo](../solutions/leetcode/design-hashmap/Solution.java)

