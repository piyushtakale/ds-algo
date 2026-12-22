# Find the Duplicate Number (`find-the-duplicate-number`)

**Difficulty:** — · **Pattern:** Index marking by adding array length · **Last revised:** 2026-12-22

## What the problem is asking

An array of n plus one integers with values in [1, n] contains exactly one duplicated value (possibly more than once). Find that duplicate without modifying the sequence in a way that breaks the problem constraints—your code marks in place then restores.

## How your solution works

1. First loop: for each index `i`, compute `index = arr[i] % n` and, if `arr[index] < n * 2`, add `n` to `arr[index]` to mark a visit.
2. Second loop: if `arr[i] / n == 2`, record `dupli = i` as the answer index pattern your code uses.
3. Third loop: restore each entry with `arr[i] % n`.
4. Return `dupli`.

## Why this approach is correct

Using values as pointers to indices turns the array into a frequency tally: adding n once tags that index as seen twice. Dividing by n after marking distinguishes unvisited, once-visited, and multiple-visit states while keeping values recoverable with modulo.

## Edge cases and common mistakes

The returned value is an index `i` where the marking detected the duplicate slot—not always the duplicate number itself; verify against problem expectation on samples. Restoration pass is required so callers see the original array. Works because values stay bounded after modulo.

## Time and space

Three linear passes: linear time in n. In-place marking uses constant extra aside from a few variables.

## If you forget the code in an interview

Use the array as scratch paper—add length once when an index gets a second pointer visit, then peel marks off with modulo.

## Links

- [LeetCode problem](https://leetcode.com/problems/find-the-duplicate-number/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/find-the-duplicate-number?list=am-300)
- [Your submission in this repo](../solutions/leetcode/find-the-duplicate-number/Solution.java)

