# Runtime: 8037 ms
# Memory: 554 MB

import sys 
sys.setrecursionlimit(200000)
class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        n=len(nums)
        dp = [[-1 for _ in range(n+1)] for _ in range(n)]
        
        def f(i,prev):
            if i==n:
                return (0,1)
            if dp[i][prev+1]!=-1:
                return dp[i][prev+1]
            not_picklen,notpick_count=f(i+1,prev)

            pick_len=0
            pick_count=0
            if prev==-1 or nums[i]>nums[prev]:
                pick_len,pick_count=f(i+1,i)
                pick_len+=1

            if (pick_len>not_picklen):
                ans=(pick_len,pick_count)
            elif (pick_len<not_picklen):
                ans=(not_picklen,notpick_count)
            else:
                ans=(pick_len,pick_count+notpick_count)
            dp[i][prev+1]=ans 
            return dp[i][prev+1]
        if n == 0:
            return 0
        
        leng,count=f(0,-1)
        return count
            