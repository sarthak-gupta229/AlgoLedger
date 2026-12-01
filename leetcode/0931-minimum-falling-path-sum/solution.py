# Runtime: 52 ms
# Memory: 23.4 MB

class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:



        n=len(matrix)
        dp=[[None for _ in range(n)]for _ in range(n)]
        def f(i,j):
            if j<0 or j>=n:
                return float("inf")
            if i==n-1:
                return matrix[i][j]
     
            if dp[i][j] is not None:
                return dp[i][j]
            down=matrix[i][j]+f(i+1,j)
            diagnolLeft=matrix[i][j]+f(i+1,j+1)
            diagnolRight=matrix[i][j]+f(i+1,j-1)
            dp[i][j]=min(down,diagnolLeft,diagnolRight)
            return dp[i][j]
        mini=float("inf")
        for c in range(0,n):
            mini=min(mini,f(0,c))
        return mini






        