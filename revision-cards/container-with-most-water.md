# Container With Most Water (`container-with-most-water`)

**Difficulty:** Medium · **Pattern:** Two pointers with greedy inward move · **Last revised:** 2026-12-22

## What the problem is asking

Given vertical lines at x-coordinates with heights, pick two lines so the formed container holds as much water as possible. Return that maximum area.

## How your solution works

1. Set `left` to 0, `right` to last index, and `max` to `Integer.MIN_VALUE`.
2. While `left < right`, compute area as `min(height[left], height[right]) * (right - left)` and update `max`.
3. If the left height is smaller, increment `left`; otherwise decrement `right`.
4. Return `max` when pointers meet.

## Why this approach is correct

Area is limited by the shorter side. Moving the pointer at the shorter line inward is the only move that might uncover a taller limiting height; moving the taller side would only shrink width without increasing the minimum height. Tracking the maximum along this walk considers every viable improvement.

## Edge cases and common mistakes

Two elements are the minimum nontrivial case—compute once and move. All equal heights still benefit from scanning inward. Very skewed arrays work because the shorter side always drives the pointer that moves.

## Time and space

Each pointer moves at most n times: linear time. Only a constant number of index variables are stored.

## If you forget the code in an interview

Wide window first; always discard the shorter wall because keeping it cannot beat a narrower but possibly taller partner.

## Links

- [LeetCode problem](https://leetcode.com/problems/container-with-most-water/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/container-with-most-water?list=am-300)
- [Your submission in this repo](../solutions/leetcode/container-with-most-water/Solution.java)

