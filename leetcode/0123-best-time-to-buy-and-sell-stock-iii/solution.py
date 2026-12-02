# Runtime: 2609 ms
# Memory: 141.3 MB

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n=len(prices)
        dp = [[[-1 for _ in range(3)] for _ in range(2)] for _ in range(n)]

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
        return f(0,1,2)

    
        