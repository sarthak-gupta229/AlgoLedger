# 122. Best Time to Buy and Sell Stock II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Greedy-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 25 ms |
| Memory | 22.2 MB |
| Submission Date | 2026-12-02T10:40:56.945Z |
| Platform | leetcode |

## Problem Statement

<p>You are given an integer array <code>prices</code> where <code>prices[i]</code> is the price of a given stock on the <code>i<sup>th</sup></code> day.</p>

<p>On each day, you may decide to buy and/or sell the stock. You can only hold <strong>at most one</strong> share of the stock at any time. However, you can sell and buy the stock multiple times on the <strong>same day</strong>, ensuring you never hold more than one share of the stock.</p>

<p>Find and return <em>the <strong>maximum</strong> profit you can achieve</em>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> prices = [7,1,5,3,6,4]
<strong>Output:</strong> 7
<strong>Explanation:</strong> Buy on day 2 (price = 1) and sell on day 3 (price = 5), profit = 5-1 = 4.
Then buy on day 4 (price = 3) and sell on day 5 (price = 6), profit = 6-3 = 3.
Total profit is 4 + 3 = 7.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> prices = [1,2,3,4,5]
<strong>Output:</strong> 4
<strong>Explanation:</strong> Buy on day 1 (price = 1) and sell on day 5 (price = 5), profit = 5-1 = 4.
Total profit is 4.
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> prices = [7,6,4,3,1]
<strong>Output:</strong> 0
<strong>Explanation:</strong> There is no way to make a positive profit, so we never buy the stock to achieve the maximum profit of 0.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= prices.length &lt;= 3 * 10<sup>4</sup></code>
- <code>0 &lt;= prices[i] &lt;= 10<sup>4</sup></code>

## Solution

```py
class Solution:
    # def maxProfit(self, prices: list[int]) -> int:
        # n=len(prices)
        # dp=[[-1,-1]for _ in range(n)]
        # def f(i,buy):
        #     if i==n:
        #         return 0
        #     if dp[i][buy]!=-1:
        #         return dp[i][buy]
        #     if buy==1:
        #         buy_pick=-prices[i]+f(i+1,0)
        #         not_buy=0+f(i+1,1)
        #         profit=max(buy_pick,not_buy)
        #     else:
        #         sell=prices[i]+f(i+1,1)
        #         not_sell=0+f(i+1,0)
        #         profit=max(sell,not_sell)
        #     dp[i][buy]=profit
        #     return dp[i][buy]
        # return f(0,1)
    
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [[-1, -1] for _ in range(n+1)]
        
        dp[n][0] = 0
        dp[n][1] = 0

        for index in range(n-1, -1, -1):
            for buy in range(0, 2):
                if buy == 1:
                    buy_p = -prices[index] + dp[index+1][0]
                    not_buy = 0 + dp[index+1][1]
                    profit = max(buy_p, not_buy)
                else:
                    sell = prices[index] + dp[index+1][1]
                    not_sell = 0 + dp[index+1][0]
                    profit = max(sell, not_sell)

                dp[index][buy] = profit

        return dp[0][1]
```

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/)
