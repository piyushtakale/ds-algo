# Reverse Words in a String (`reverse-words-in-a-string`)

**Difficulty:** Medium · **Pattern:** Trim, compact tokens, reverse in place · **Last revised:** 2026-12-22

## What the problem is asking

Return a string with words separated by single spaces in reverse order, with no leading or trailing spaces.

## How your solution works

1. `trim` the input and `split` on spaces with limit -1 to keep empty tokens from consecutive spaces.
2. Compact non-empty trimmed tokens into the front of `arr`, counting valid words as `c`.
3. Swap pairs in the first `c` slots to reverse word order in the array.
4. Return `String.join(" ", Arrays.copyOfRange(arr, 0, c))`.

## Why this approach is correct

Splitting breaks on space boundaries; compaction removes gaps from multiple spaces. Reversing the token array reverses word order without building a stack. Joining with a single space produces normalized spacing.

## Edge cases and common mistakes

Strings with many consecutive spaces shrink to one space between words after compaction. All-empty after trim yields `c == 0` and an empty join. Leading or trailing spaces are trimmed away before split.

## Time and space

Linear in string length for split, compaction, and join. The token array uses linear extra space.

## If you forget the code in an interview

Split, squeeze blanks out of the token list, swap tokens from both ends inward, join once.

## Links

- [LeetCode problem](https://leetcode.com/problems/reverse-words-in-a-string/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/reverse-words-in-a-string?list=am-300)
- [Your submission in this repo](../solutions/leetcode/reverse-words-in-a-string/Solution.java)

