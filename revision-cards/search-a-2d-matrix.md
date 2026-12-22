# Search a 2D Matrix (`search-a-2d-matrix`)

**Difficulty:** Medium · **Pattern:** Binary search on last column then row · **Last revised:** 2026-12-22

## What the problem is asking

In a matrix where each row is sorted left to right and the first element of a row is greater than the last element of the previous row, decide if a target exists.

## How your solution works

1. Handle empty row or column early with false.
2. Binary search rows using the value in the last column `mat[mid][j]` with `j = c-1`: if last column value is less than target, move down; else move up.
3. Pin `row = left` after row search; check `mat[row][left]` and endpoints as you go.
4. Binary search within that row on indices `[0, c-1]` comparing `mat[row][mid]` to target.
5. Return true if `mat[row][left]` equals target after search; otherwise false.

## Why this approach is correct

The last column is strictly increasing down the rows under the problem constraints, so binary search on it finds a row whose last entry is at least as large as earlier rows' ends, landing on the only row that might contain the target. A second binary search on that row exploits sorted rows.

## Edge cases and common mistakes

You check `mat[left][j]` before row binary search catches targets sitting on corner cells. When `left == right` in row search, ensure you still verify the final cell in the column search path. Empty matrix returns false immediately.

## Time and space

Two binary searches: logarithmic in row count plus logarithmic in column count. Constant extra aside from indices.

## If you forget the code in an interview

Hunt the row using the right-edge staircase, then ordinary binary search across that single row.

## Links

- [LeetCode problem](https://leetcode.com/problems/search-a-2d-matrix/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/search-a-2d-matrix?list=am-300)
- [Your submission in this repo](../solutions/leetcode/search-a-2d-matrix/Solution.java)

