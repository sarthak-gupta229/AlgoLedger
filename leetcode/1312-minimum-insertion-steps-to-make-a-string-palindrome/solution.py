# Runtime: 1354 ms
# Memory: 36.7 MB

class Solution:
    def minInsertions(self, s: str) -> int:
        r=s[::-1]
        n=len(s)
        dp=[[-1 for _ in range(n)]for _ in range(n)]

        def f(idx1,idx2):
            if idx1<0 or idx2<0:
                return 0
            if dp[idx1][idx2]!=-1:
                return dp[idx1][idx2]
            if s[idx1]==r[idx2]:
                dp[idx1][idx2]=1+f(idx1-1,idx2-1)
                return dp[idx1][idx2]
            else:
                dp[idx1][idx2]=0+max(f(idx1-1,idx2),f(idx1,idx2-1))
            return dp[idx1][idx2]
        lcs=f(n-1,n-1) 
        return len(s)-lcs
        