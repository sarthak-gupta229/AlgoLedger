# Runtime: 214 ms
# Memory: 20.1 MB

from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
    
        if grid[0][0]==1:
            return -1
        r=len(grid)
        c=len(grid[0])
        if r==1 and c==1:
            return 1
        distance=[[float('inf')for _ in range(c)]for _ in range(r)]
        distance[0][0]=0
        que=deque()
        que.append([1,0,0])

        while que:
            dist,i,j=que.popleft()
            for x,y in [[1,0], [1,1], [0,1], [-1,1],[-1,0], [-1,-1], [0,-1], [1,-1]]:
                new_i,new_j=i+x,j+y
                if new_i<0 or new_i>=r or new_j<0 or new_j>=c:
                    continue 
                if grid[new_i][new_j]==1:
                    continue
                dist_travel=dist+1
                if dist_travel<distance[new_i][new_j]:
                    distance[new_i][new_j]=dist_travel
                    que.append([dist_travel,new_i,new_j])
        if distance[r-1][c-1]==float("inf"):
            return -1
        return distance[r-1][c-1]




        