# Runtime: 1 ms
# Memory: 19.3 MB

from collections import deque
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
        adjlist=[[]for _ in range(numCourses)]
        for u,v in prerequisites:
            adjlist[u].append(v)
        ans=[]
        def bfs(u,v):
            visited=[0 for _ in range(numCourses)]
            que=deque()
            que.append(u)
            visited[u]=1

            while que:
                node=que.popleft()
                if node==v:
                    return True 
                for adjnode in adjlist[node]:
                    if visited[adjnode]==0:
                        que.append(adjnode)
                        visited[adjnode]=1
            return False

        for u,v in queries:
            result=bfs(u,v)
            ans.append(result)
        return ans 





            