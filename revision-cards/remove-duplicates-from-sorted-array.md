# Remove Duplicates from Sorted Array (`remove-duplicates-from-sorted-array`)

**Difficulty:** Easy · **Pattern:** Slow writer for unique sorted values · **Last revised:** 2026-12-22

## What the problem is asking

Remove duplicates in-place from a sorted integer array so each value appears at most once. Return k, the count of unique elements, with the first k slots holding those values in order.

## How your solution works

1. If length is 0, the loops still work; otherwise start with `k = 1` and `num = nums[0]` as the last written unique.
2. Scan from index 1 while comparing `nums[i]` to `num`.
3. When `nums[i]` differs, write it at `nums[k++]` and set `num` to that new value.
4. Return `k` as the unique count.

## Why this approach is correct

Sorted input groups equal values together, so a single comparison against the last kept value detects a new unique. The write pointer `k` always marks the next slot for a new distinct element, preserving order among uniques.

## Edge cases and common mistakes

Length 0 or 1 returns k unchanged. All identical elements leave k = 1. No extra clearing is required beyond the first k positions for grading on typical platforms.

## Time and space

One pass: linear time in array length. In-place with only two index variables—constant extra space.

## If you forget the code in an interview

Sorted means duplicates are neighbors—slow pointer writes only when the neighbor differs from the last kept value.

## Links

- [LeetCode problem](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/remove-duplicates-from-sorted-array?list=am-300)
- [Your submission in this repo](../solutions/leetcode/remove-duplicates-from-sorted-array/Solution.java)

