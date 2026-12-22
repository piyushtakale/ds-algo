# Zigzag Conversion (`zigzag-conversion`)

**Difficulty:** Medium · **Pattern:** Index jumping simulation on zigzag read order · **Last revised:** 2026-12-22

## What the problem is asking

Arrange the characters of a string into a zigzag pattern with a given number of rows, then read line by line and return that concatenation.

## How your solution works

1. If `numRows` is not strictly between 1 and `n`, return the original string unchanged.
2. Allocate `ans` and copy source characters from `og` using a walking index `j` and alternating jump sizes.
3. Start `j` at `getJumpPoint(0, n, numRows)` which returns `(numRows - 1) * 2`, and place `og[0]` at `ans[0]`.
4. For each output position, when `j` goes past the end, reset to the next starting row and adjust `jumpera` / `jumperb` for the down-then-up stride pattern.
5. Toggle between the two jump distances after each step until the output array is filled, then return `new String(ans)`.

## Why this approach is correct

Zigzag traversal visits indices in a periodic pattern: a long vertical step followed by a shorter diagonal step. Your loop mimics that walk by alternating jump lengths derived from row count, filling the output in row-major read order without explicitly building row buckets.

## Edge cases and common mistakes

When `numRows == 1` or `numRows >= n`, you correctly skip transformation. Off-by-one on jump tuning is easy—your `getJumpPoint` encodes the vertical span `(rows - 1) * 2`. Very short strings should still return unchanged.

## Time and space

You touch each output position once: linear time in string length. The answer buffer uses linear extra space.

## If you forget the code in an interview

Simulate the cursor that reads the zigzag: alternate two step sizes based on row count instead of materializing every row.

## Links

- [LeetCode problem](https://leetcode.com/problems/zigzag-conversion/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/zigzag-conversion?list=am-300)
- [Your submission in this repo](../solutions/leetcode/zigzag-conversion/Solution.java)

