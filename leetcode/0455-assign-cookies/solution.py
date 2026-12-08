# Runtime: 22 ms
# Memory: 21.8 MB

class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        n = len(g)
        m = len(s)
        c = 0
        g.sort()
        s.sort()
        l = 0
        r = 0

        while l < m and r < n:
            if s[l] >= g[r]:
                c += 1
                l += 1
                r += 1
            else:
                l += 1

        return c
        
