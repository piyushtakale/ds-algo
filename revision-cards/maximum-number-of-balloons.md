# Maximum Number of Balloons (`maximum-number-of-balloons`)

**Difficulty:** Easy · **Pattern:** Frequency compare against word template · **Last revised:** 2026-12-22

## What the problem is asking

Given text, count how many times you can spell the word balloon using available letters (each use consumes one of each required letter).

## How your solution works

1. Build `balloonMap` with frequency needed for each letter in `balloon`.
2. Scan `text`, increment counts in `map` only for letters that appear in balloon.
3. For each letter required by balloon, if text lacks it return 0; else divide text count by needed count per balloon.
4. Take the minimum of those division results across letters and return it.

## Why this approach is correct

Each balloon instance consumes a fixed multiset of letters; dividing available counts by per-word requirements yields how many instances that letter allows. The minimum across letters is the bottleneck count.

## Edge cases and common mistakes

Letter `o` appears twice in balloon—your template map encodes that, so division uses the correct denominator. Missing any required letter forces immediate 0. Ignore letters outside balloon when counting text.

## Time and space

Linear scan of text plus constant work over five letters. Hash maps bounded by small alphabet.

## If you forget the code in an interview

Count usable letters, scale by how many each balloon needs, answer is the smallest quota.

## Links

- [LeetCode problem](https://leetcode.com/problems/maximum-number-of-balloons/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/maximum-number-of-balloons?list=am-300)
- [Your submission in this repo](../solutions/leetcode/maximum-number-of-balloons/Solution.java)

