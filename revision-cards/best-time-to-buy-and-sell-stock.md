# Best Time to Buy and Sell Stock (`best-time-to-buy-and-sell-stock`)

**Difficulty:** Easy · **Pattern:** One transaction minimum buy tracking · **Last revised:** 2026-12-22

## What the problem is asking

With one purchase and one sale on different days, maximize profit from an array of daily prices.

## How your solution works

1. Initialize `profit` to 0 and `min` to `prices[0]`.
2. Loop `i` from 1 while updating profit when `prices[i] - min` beats `profit`.
3. If `prices[i]` is below `min`, lower `min` to that price.
4. Return `profit` after scanning all days.

## Why this approach is correct

Any optimal sale on day i pairs with the cheapest buy on or before that day, which is exactly `min` at i. Tracking the best difference while updating the running minimum evaluates every profitable pair in one pass.

## Edge cases and common mistakes

Decreasing-only prices leave profit at 0. A single day cannot trade. Large spreads pick the global minimum before the maximum that follows it.

## Time and space

One pass: linear time. Constant extra variables.

## If you forget the code in an interview

Cheapest buy so far on the left, best spread seen when today sells high.

## Links

- [LeetCode problem](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/best-time-to-buy-and-sell-stock?list=am-300)
- [Your submission in this repo](../solutions/leetcode/best-time-to-buy-and-sell-stock/Solution.java)

