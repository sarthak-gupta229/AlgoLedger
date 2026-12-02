# Runtime: 64 ms
# Memory: 32.5 MB

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n=len(prices)
        dp=[[-1,-1]for _ in range(n)]
        def f(i,buy):
            if i==n:
                return 0
            if dp[i][buy]!=-1:
                return dp[i][buy]
            if buy==1:
                buy_pick=-prices[i]+f(i+1,0)
                not_buy=0+f(i+1,1)
                profit=max(buy_pick,not_buy)
            else:
                sell=prices[i]+f(i+1,1)
                not_sell=0+f(i+1,0)
                profit=max(sell,not_sell)
            dp[i][buy]=profit
            return dp[i][buy]
        return f(0,1)