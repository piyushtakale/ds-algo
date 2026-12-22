# Middle of the Linked List (`middle-of-the-linked-list`)

**Difficulty:** Easy · **Pattern:** Slow and fast pointer walk · **Last revised:** 2026-12-22

## What the problem is asking

Return the middle node of a singly linked list. If two middles exist, return the second one.

## How your solution works

1. Start `slow` and `fast` at `head`.
2. Loop forever: if `fast.next` is null, return `slow` (even length case first middle check).
3. Advance `slow` one step and `fast` two steps via `fast = fast.next` then another next when continuing.
4. If after advancing `fast.next` becomes null, return `slow` (second middle for even length).
5. Otherwise continue the loop.

## Why this approach is correct

Fast moves twice as fast, so when fast hits the end slow sits at the midpoint. Your double end-check returns the later middle when length is even by examining `fast.next` before and after micro-advances.

## Edge cases and common mistakes

Single-node list returns that node when fast.next is null immediately. Two-node list should return the second node per problem tie rule—your checks target that. Null head is not handled explicitly.

## Time and space

Linear in list length—fast reaches end in about n over 2 steps. Constant extra pointers.

## If you forget the code in an interview

Tortoise and hare—when hare cannot take two steps, tortoise is at the middle (second middle if even).

## Links

- [LeetCode problem](https://leetcode.com/problems/middle-of-the-linked-list/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/middle-of-the-linked-list?list=am-300)
- [Your submission in this repo](../solutions/leetcode/middle-of-the-linked-list/Solution.java)

