# Runtime: 146 ms
# Memory: 25.2 MB

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n=len(word1)
        m=len(word2)
        dp=[[-1 for _ in range(m)]for _ in range(n)]

        def f(idx1,idx2):
            if idx1<0 or idx2<0:
                return 0
            if dp[idx1][idx2]!=-1:
                return dp[idx1][idx2]
            if word1[idx1]==word2[idx2]:
                dp[idx1][idx2]= 1+f(idx1-1,idx2-1)
                return dp[idx1][idx2]
            dp[idx1][idx2]=0+max(f(idx1-1,idx2),f(idx1,idx2-1))
            return dp[idx1][idx2]
        Del=n-f(n-1,m-1)
        add=m-f(n-1,m-1)
        return Del+add

        