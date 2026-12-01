# Runtime: 20 ms
# Memory: 21.6 MB

class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n=len(triangle)
        m=len(triangle[0])
        dp=[[float('inf') for _ in range(n)]for _ in range(n)]
        def f(i,j):
            if i==n-1:
                return triangle[i][j]
            if dp[i][j]!=float('inf'): 
                return dp[i][j]
            down=triangle[i][j]+f(i+1,j)
            diagnal=triangle[i][j]+f(i+1,j+1)
            dp[i][j]=min(diagnal,down)
            return dp[i][j]
        return f(0,0)


        