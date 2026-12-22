# Valid Parentheses (`valid-parentheses`)

**Difficulty:** Easy · **Pattern:** Stack-like array for bracket matching · **Last revised:** 2026-12-22

## What the problem is asking

Given a string containing only brackets `()[]{}`, determine whether it is valid: every opener has a matching closer in the correct order.

## How your solution works

1. Convert the string to a char array and use a manual stack array with index `pointer` starting at -1.
2. On an opening bracket, push it with `stack[++pointer] = c`.
3. On a closing bracket, if the stack is empty (`pointer == -1`), return false.
4. For `}`, `]`, or `)`, verify the top matches the expected opener; if not, return false; else decrement `pointer`.
5. After the scan, return true only if `pointer == -1` (all openers matched).

## Why this approach is correct

The most recent unmatched opener must close next—last-in-first-out order. Checking the stack top against each closer enforces correct nesting and type. Ending with an empty stack means every opener was paired.

## Edge cases and common mistakes

A string starting with a closer fails immediately. Strings with only openers leave a nonempty stack. Interleaved types like `([)]` fail when the top type does not match.

## Time and space

Each character is pushed or popped once: linear time. The stack array is at most the string length in the worst case.

## If you forget the code in an interview

Open pushes, close must cancel the latest open—empty stack at the end wins.

## Links

- [LeetCode problem](https://leetcode.com/problems/valid-parentheses/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/valid-parentheses?list=am-300)
- [Your submission in this repo](../solutions/leetcode/valid-parentheses/Solution.java)

