# Runtime: 69 ms
# Memory: 28.6 MB

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit=0
        mini=float("inf")
        for i in range(len(prices)):
            mini=min(mini,prices[i])
            max_profit=max(max_profit,prices[i]-mini)
        return max_profit


        