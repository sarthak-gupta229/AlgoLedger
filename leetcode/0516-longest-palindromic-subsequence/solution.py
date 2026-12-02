# Runtime: 1576 ms
# Memory: 101.9 MB

class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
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
        return f(n-1,n-1) 

    #tabulation
    # def longestCommonSubsequence(self, text1: str, text2: str) -> int:
    #     n = len(text1)
    #     m = len(text2)

    #     dp = [[-1 for _ in range(m+1)] for _ in range(n+1)]

    #     for ind2 in range(0, m+1):
    #         dp[0][ind2] = 0

    #     for ind1 in range(0, n+1):
    #         dp[ind1][0] = 0

    #     for ind1 in range(1, n+1):
    #         for ind2 in range(1, m+1):
    #             if text1[ind1-1] == text2[ind2-1]:
    #                 dp[ind1][ind2] = 1 + dp[ind1-1][ind2-1]
    #             else:
    #                 dp[ind1][ind2] = max(dp[ind1-1][ind2],
    #                                     dp[ind1][ind2-1])

    #     return dp[n][m]

    # def longestPalindromeSubseq(self, s: str) -> int:
    #     s1 = s
    #     s2 = s[::-1]

    #     return self.longestCommonSubsequence(s1, s2)