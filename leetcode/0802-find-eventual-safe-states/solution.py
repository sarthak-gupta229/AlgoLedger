# Runtime: 60 ms
# Memory: 26 MB

class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n=len(graph)
        ans=[]
        adj_list=[[]for _ in range(n)]
        indegree=[0 for _ in range(n)]

        for i in range(n):
            for j in graph[i]:
                adj_list[j].append(i)
    
        for i in range(n):
            for j in adj_list[i]:
                indegree[j]+=1

        que=deque()
        for i in range(n):
            if indegree[i]==0:
                que.append(i)
        while que:
            e=que.popleft()
            ans.append(e)
            for node in adj_list[e]:
                indegree[node]-=1
                if indegree[node]==0:
                    que.append(node)
        ans.sort()
        return ans 