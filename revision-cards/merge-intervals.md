# Merge Intervals (`merge-intervals`)

**Difficulty:** Medium · **Pattern:** Sort by start then sweep merge · **Last revised:** 2026-12-22

## What the problem is asking

Merge all overlapping intervals and return a list of disjoint intervals covering the same union.

## How your solution works

1. Sort `intervals` by ascending start `a[0]`.
2. Track current merged bounds `small` (start) and `big` (end) from the first interval.
3. Walk `i` from 1; if `intervals[i][0] <= big`, extend `big` to the larger of `big` and `intervals[i][1]`.
4. Otherwise push `[small, big]` to `merges`, then reset `small` and `big` to the new interval.
5. After the loop, append the final interval and convert `merges` to a `int[][]` with `toArray`.

## Why this approach is correct

Sorted starts ensure you only need to compare against the latest active interval. Overlap is exactly `next.start <= current.end`; extending `big` absorbs chained overlaps. Flushing when a gap appears preserves disjoint merged pieces in order.

## Edge cases and common mistakes

Empty input would throw on `intervals[0]`—not in typical tests. Touching intervals like `[1,2]` and `[2,3]` merge because start equals end. Single interval returns one pair.

## Time and space

Sorting dominates: n log n intervals; the sweep is linear. Output list is linear in the number of merged intervals.

## If you forget the code in an interview

Sort starts, keep a live `[small,big]`; when the next start slips inside, stretch the end—otherwise ship the live interval and start fresh.

## Links

- [LeetCode problem](https://leetcode.com/problems/merge-intervals/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/merge-intervals?list=am-300)
- [Your submission in this repo](../solutions/leetcode/merge-intervals/Solution.java)

