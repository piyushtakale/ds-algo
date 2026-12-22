# Add Two Numbers (`add-two-numbers`)

**Difficulty:** Medium · **Pattern:** Linked list digit-by-digit addition with carry · **Last revised:** 2026-12-22

## What the problem is asking

Two non-empty linked lists represent non-negative integers in reverse digit order. Add the two numbers and return the sum as a linked list in the same reverse-digit format.

## How your solution works

1. Use pointers `temp1` and `temp2` on the two lists, a dummy head, and `temp` to build the answer list.
2. While both nodes exist, add their values plus `prevsum` (carry), advance both pointers, append a new node with `num % 10`, and set `prevsum = num / 10`.
3. Drain whichever list still has nodes, still folding in `prevsum` each step.
4. If carry remains after both lists end, append one more node with that carry.
5. Return `head.next` to skip the dummy.

## Why this approach is correct

Digits are aligned by position because both lists use least-significant digit first. Adding with a running carry matches grade-school addition. Processing leftover digits on one list handles different lengths. A final carry node covers cases like 99 + 1.

## Edge cases and common mistakes

Lists of different lengths rely on the two tail loops. When one list ends mid-carry, the remaining carry still propagates. Ensure you do not drop a final carry when `prevsum` is non-zero after both lists are null.

## Time and space

Time is linear in the total number of digits (nodes) across both lists. Extra space is constant aside from the output nodes you must allocate.

## If you forget the code in an interview

Walk both lists in parallel; each new digit is sum mod 10, carry is sum divided by 10, then clean up the longer tail and a possible last carry node.

## Links

- [LeetCode problem](https://leetcode.com/problems/add-two-numbers/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/add-two-numbers?list=am-300)
- [Your submission in this repo](../solutions/leetcode/add-two-numbers/Solution.java)

