# Intersection of Two Linked Lists (`intersection-of-two-linked-lists`)

**Difficulty:** Easy · **Pattern:** Two-pointer head swap after exhausting a list · **Last revised:** 2026-12-22

## What the problem is asking

Given heads of two singly linked lists that may intersect later, return the node where they merge, or null if they never share nodes.

## How your solution works

1. Start pointers `one` at `headA` and `two` at `headB`.
2. While `one != two`, advance each pointer; when a pointer hits null, jump it to the other list's head.
3. Return `one` when they coincide (either at the intersection or both null).

## Why this approach is correct

After swapping heads at the end of a list, each pointer has walked the same total length: length A plus length B. That alignment synchronizes them at the intersection if one exists, or both become null if not.

## Edge cases and common mistakes

Lists that never meet end with both pointers null—return null. Intersection at the first node is found immediately once aligned. Unequal list lengths are handled by the swap trick without measuring lengths explicitly.

## Time and space

Each pointer traverses at most twice the combined length: linear in total nodes. Constant extra pointers.

## If you forget the code in an interview

Walk both lists; when you fall off one, restart on the other—equal total steps meet at the merge or at null.

## Links

- [LeetCode problem](https://leetcode.com/problems/intersection-of-two-linked-lists/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/intersection-of-two-linked-lists?list=am-300)
- [Your submission in this repo](../solutions/leetcode/intersection-of-two-linked-lists/Solution.java)

