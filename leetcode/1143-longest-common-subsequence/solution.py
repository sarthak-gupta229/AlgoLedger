# Runtime: 1016 ms
# Memory: 57.5 MB

class Solution:

    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n = len(text1)
        m = len(text2)
        dp=[[-1 for _ in range(m)]for _ in range(n)]
        
        def f(idx1,idx2):
            if idx1<0 or idx2<0:
                return 0
            if dp[idx1][idx2]!=-1:
                return dp[idx1][idx2]
            if text1[idx1]==text2[idx2]:
                dp[idx1][idx2]= 1+f(idx1-1,idx2-1)
                return dp[idx1][idx2]
            dp[idx1][idx2]=0+max(f(idx1-1,idx2),f(idx1,idx2-1))
            return dp[idx1][idx2]
        return f(n-1,m-1)