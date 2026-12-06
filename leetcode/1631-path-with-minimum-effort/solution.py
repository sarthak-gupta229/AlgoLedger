# Runtime: 277 ms
# Memory: 20.8 MB

import heapq
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:

        r=len(heights)
        c=len(heights[0])

        distance=[[float('inf')for _ in range(c)]for _ in range(r)]
        distance[0][0]=0
        que=[[0,0,0]] #eff,i,j

        while que:
            diff,i,j=heapq.heappop(que)
            if i==r-1 and j==c-1:
                return diff
            for x,y in [[1,0],[0,1],[-1,0], [0,-1]]:
                new_i,new_j=i+x,j+y
                if new_i<0 or new_i>=r or new_j<0 or new_j>=c:
                    continue 
                new_diff=max(diff,abs(heights[new_i][new_j]-heights[i][j]))
                if new_diff<distance[new_i][new_j]:
                    distance[new_i][new_j]=new_diff
                    heapq.heappush(que,[new_diff,new_i,new_j])
        
        