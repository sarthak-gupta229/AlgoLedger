# 802. Find Eventual Safe States

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Graph_Theory-blue) ![Topic](https://img.shields.io/badge/Topic-Topological_Sort-blue) ![Topic](https://img.shields.io/badge/Topic-Kosaraju's_Algorithm-blue) ![Topic](https://img.shields.io/badge/Topic-Tarjan's_SCC_Algorithm-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 60 ms |
| Memory | 26 MB |
| Submission Date | 2026-12-05T20:59:15.333Z |
| Platform | leetcode |

## Problem Statement

<p>There is a directed graph of <code>n</code> nodes with each node labeled from <code>0</code> to <code>n - 1</code>. The graph is represented by a <strong>0-indexed</strong> 2D integer array <code>graph</code> where <code>graph[i]</code> is an integer array of nodes adjacent to node <code>i</code>, meaning there is an edge from node <code>i</code> to each node in <code>graph[i]</code>.</p>

<p>A node is a <strong>terminal node</strong> if there are no outgoing edges. A node is a <strong>safe node</strong> if every possible path starting from that node leads to a <strong>terminal node</strong> (or another safe node).</p>

<p>Return <em>an array containing all the <strong>safe nodes</strong> of the graph</em>. The answer should be sorted in <strong>ascending</strong> order.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="Illustration of graph" src="https://s3-lc-upload.s3.amazonaws.com/uploads/2018/03/17/picture1.png" style="height: 171px; width: 600px;" />
<pre>
<strong>Input:</strong> graph = [[1,2],[2,3],[5],[0],[5],[],[]]
<strong>Output:</strong> [2,4,5,6]
<strong>Explanation:</strong> The given graph is shown above.
Nodes 5 and 6 are terminal nodes as there are no outgoing edges from either of them.
Every path starting at nodes 2, 4, 5, and 6 all lead to either node 5 or 6.</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> graph = [[1,2,3,4],[1,2],[3,4],[0,4],[]]
<strong>Output:</strong> [4]
<strong>Explanation:</strong>
Only node 4 is a terminal node, and every path starting at node 4 leads to node 4.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>n == graph.length</code>
- <code>1 &lt;= n &lt;= 10<sup>4</sup></code>
- <code>0 &lt;= graph[i].length &lt;= n</code>
- <code>0 &lt;= graph[i][j] &lt;= n - 1</code>
- <code>graph[i]</code> is sorted in a strictly increasing order.
- The graph may contain self-loops.
- The number of edges in the graph will be in the range <code>[1, 4 * 10<sup>4</sup>]</code>.

## Solution

```py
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
```

[View on LeetCode](https://leetcode.com/problems/find-eventual-safe-states/)
