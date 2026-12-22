# Valid Palindrome (`valid-palindrome`)

**Difficulty:** Easy · **Pattern:** Sanitize string then two-pointer compare · **Last revised:** 2026-12-22

## What the problem is asking

Given a string, check whether it is a palindrome after keeping only alphanumeric characters and ignoring case.

## How your solution works

1. Lowercase the string, strip non-alphanumeric characters with `replaceAll`, and copy to `arr`.
2. Set `i = 0`, `j = arr.length - 1`.
3. While `i < j`, if `arr[i] != arr[j]` return false; otherwise move both pointers inward.
4. Return true if the loop finishes.

## Why this approach is correct

Preprocessing leaves only characters that matter for the palindrome test in a uniform case. Two pointers compare symmetric positions; any mismatch proves non-palindrome, and surviving to the center means symmetry holds throughout.

## Edge cases and common mistakes

Empty or all-punctuation strings become empty arrays and return true. Your `System.out.println` on the char array is debug noise on LeetCode but harmless to logic. Mixed case is handled by lowercasing first.

## Time and space

Sanitization scans the string once; comparison is linear in cleaned length. Extra space holds the cleaned char array.

## If you forget the code in an interview

Clean to letters and digits, then meet in the middle—any mismatch breaks the palindrome.

## Links

- [LeetCode problem](https://leetcode.com/problems/valid-palindrome/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/valid-palindrome?list=am-300)
- [Your submission in this repo](../solutions/leetcode/valid-palindrome/Solution.java)

