# Runtime: 3 ms
# Memory: 20.1 MB

from collections import deque 
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        ans=[]
        adj_list=[[]for _ in range(numCourses)]
        indegree=[0 for _ in range(numCourses)]

        for u,v in prerequisites:
            adj_list[u].append(v)
            indegree[v]+=1
        que=deque()
        for i in range(numCourses):
            if indegree[i]==0:
                que.append(i)
        while que:
            e=que.popleft()
            ans.append(e)
            for node in adj_list[e]:
                indegree[node]-=1
                if indegree[node]==0:
                    que.append(node)
        if len(ans)==numCourses:
            return True 
        else:
            return False








        