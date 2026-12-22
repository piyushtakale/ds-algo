# Count and Say (`count-and-say`)

**Difficulty:** — · **Pattern:** Recursive run-length encoding rows · **Last revised:** 2026-12-22

## What the problem is asking

Generate the nth term of the count-and-say sequence: each term describes the previous term as repetitions followed by the digit being repeated, starting from "1".

## How your solution works

1. Base case: if `n == 1`, return the string `"1"`.
2. Recursively obtain the previous row `s = countAndSay(n - 1)`.
3. Scan `s` with running `count` and current `letter`, extending `count` while characters match.
4. On change, append `count` then `letter` to `res`, reset count and letter.
5. After the loop, append the final run and return `res`.

## Why this approach is correct

Each row is a deterministic length-encoding of the prior row, so recursion reaches the base and builds upward. The local run-length scan groups identical consecutive digits exactly as the rule specifies.

## Edge cases and common mistakes

Large `n` can make strings grow quickly—recursion depth is n so very large n risks stack limits. Single-character previous rows still emit one count-digit pair at the end. Ensure the final run after the loop is appended—your code does this with `res = res + count + letter`.

## Time and space

Time grows with the total length of generated strings across levels—much larger than linear in n alone. Recursion uses stack space linear in n.

## If you forget the code in an interview

Build row n by reading row n-1 aloud: compress equal neighbors into count-then-digit chunks.

## Links

- [LeetCode problem](https://leetcode.com/problems/count-and-say/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/count-and-say?list=am-300)
- [Your submission in this repo](../solutions/leetcode/count-and-say/Solution.java)

