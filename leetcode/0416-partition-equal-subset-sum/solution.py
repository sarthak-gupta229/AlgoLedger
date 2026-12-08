# Runtime: 3216 ms
# Memory: 178.1 MB

class Solution:
    def canPartition(self, arr: list[int]) -> bool:
        n=len(arr)
        total_sum = sum(arr)
        if total_sum%2!=0:
            return False
        target=total_sum//2

        dp=[[-1 for _ in range(0,target+1)] for _ in range(0,n)]
        def f(i,total):
            if total==0:
                return True 
            if i < 0:
                return False
            
            if i == 0:
                return arr[0] == total
                
            if dp[i][total] != -1:
                return dp[i][total]
                
            not_pick=f(i-1,total)
            pick=False
            if arr[i]<=total:
                pick=f(i-1,total-arr[i])
            dp[i][total]=pick or not_pick
            return dp[i][total]
        return f(n-1,target)
        