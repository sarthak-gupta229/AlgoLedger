# 188. Best Time to Buy and Sell Stock IV

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 274 ms |
| Memory | 36.7 MB |
| Submission Date | 2026-12-02T12:31:48.190Z |
| Platform | leetcode |

## Problem Statement

<p>You are given an integer array <code>prices</code> where <code>prices[i]</code> is the price of a given stock on the <code>i<sup>th</sup></code> day, and an integer <code>k</code>.</p>

<p>Find the maximum profit you can achieve. You may complete at most <code>k</code> transactions: i.e. you may buy at most <code>k</code> times and sell at most <code>k</code> times.</p>

<p><strong>Note:</strong> You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> k = 2, prices = [2,4,1]
<strong>Output:</strong> 2
<strong>Explanation:</strong> Buy on day 1 (price = 2) and sell on day 2 (price = 4), profit = 4-2 = 2.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> k = 2, prices = [3,2,6,5,0,3]
<strong>Output:</strong> 7
<strong>Explanation:</strong> Buy on day 2 (price = 2) and sell on day 3 (price = 6), profit = 6-2 = 4. Then buy on day 5 (price = 0) and sell on day 6 (price = 3), profit = 3-0 = 3.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= k &lt;= 100</code>
- <code>1 &lt;= prices.length &lt;= 1000</code>
- <code>0 &lt;= prices[i] &lt;= 1000</code>

## Solution

```py
class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n=len(prices)
        dp = [[[-1 for _ in range(k+1)] for _ in range(2)] for _ in range(n)]

        def f(i,buy,limit):
            if i==n:
                return 0
            if limit==0:
                return 0
            if dp[i][buy][limit]!=-1:
                return dp[i][buy][limit]
            if buy==1:
                buy_pick=-prices[i]+f(i+1,0,limit)
                not_buy=0+f(i+1,1,limit)
                profit=max(buy_pick,not_buy)
            else:
                sell=prices[i]+f(i+1,1,limit-1)
                not_sell=0+f(i+1,0,limit)
                profit=max(sell,not_sell)
            dp[i][buy][limit]=profit
            return dp[i][buy][limit]
        return f(0,1,k)
```

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/)
