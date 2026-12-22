# Best Time to Buy and Sell Stock II (`best-time-to-buy-and-sell-stock-ii`)

**Difficulty:** Medium · **Pattern:** Greedy capture positive daily deltas · **Last revised:** 2026-12-22

## What the problem is asking

Maximize profit when you may complete as many transactions as you like (no overlapping holdings), still one share at a time.

## How your solution works

1. Set `profit` to 0.
2. Walk backward from the last day: compute `t = prices[i] - prices[i - 1]`.
3. Whenever `t > 0`, add `t` to `profit`.
4. Return total `profit`.

## Why this approach is correct

Any ascent from one day to the next can be captured as its own buy-sell pair, and summing positive day-to-day gains equals the maximum achievable with unlimited trades because holding across rises aggregates the same profit.

## Edge cases and common mistakes

Flat or declining stretches contribute zero. Large single jumps still count once via that day’s delta. Only adjacent differences are used—no explicit transaction list is built.

## Time and space

Single backward scan: linear time. Constant space.

## If you forget the code in an interview

Add every uphill step between neighbors—mountains become a pile of unit profits.

## Links

- [LeetCode problem](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/best-time-to-buy-and-sell-stock-ii?list=am-300)
- [Your submission in this repo](../solutions/leetcode/best-time-to-buy-and-sell-stock-ii/Solution.java)

