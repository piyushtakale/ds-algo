# Isomorphic Strings (`isomorphic-strings`)

**Difficulty:** Easy · **Pattern:** Bidirectional character mapping · **Last revised:** 2026-12-22

## What the problem is asking

Determine whether two strings can map characters to each other one-to-one in order (isomorphic).

## How your solution works

1. Maintain `map` from s-character to t-character and `amap` from t-character back to s-character.
2. Walk index `i`; let `a` and `b` be the paired characters at `i`.
3. If `a` is mapped, require the mapped value equals `b`; else if `b` is already mapped to a different s-character, return false.
4. Otherwise insert both directions `a -> b` and `b -> a`.
5. Return true if no conflict appears.

## Why this approach is correct

Isomorphism needs both directions consistent: one s-character cannot map to two t-characters, and one t-character cannot receive two s-characters. Checking existing mappings before inserting new pairs enforces that bijection on the fly.

## Edge cases and common mistakes

Different lengths would eventually index out of bounds—problem usually gives equal lengths. Characters repeating must repeat identically on the other side. Distinct characters mapping to the same target are caught by `amap`.

## Time and space

Single pass linear in string length. Two hash maps bounded by alphabet size.

## If you forget the code in an interview

Lock pairs in both directions—if either side already promised something else, it is not isomorphic.

## Links

- [LeetCode problem](https://leetcode.com/problems/isomorphic-strings/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/isomorphic-strings?list=am-300)
- [Your submission in this repo](../solutions/leetcode/isomorphic-strings/Solution.java)

