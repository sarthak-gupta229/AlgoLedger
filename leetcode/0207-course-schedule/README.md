# 207. Course Schedule

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Graph_Theory-blue) ![Topic](https://img.shields.io/badge/Topic-Topological_Sort-blue) ![Topic](https://img.shields.io/badge/Topic-Directed_Acyclic_Graph-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 3 ms |
| Memory | 20.1 MB |
| Submission Date | 2026-12-05T18:55:23.073Z |
| Platform | leetcode |

## Problem Statement

<p>There are a total of <code>numCourses</code> courses you have to take, labeled from <code>0</code> to <code>numCourses - 1</code>. You are given an array <code>prerequisites</code> where <code>prerequisites[i] = [a<sub>i</sub>, b<sub>i</sub>]</code> indicates that you <strong>must</strong> take course <code>b<sub>i</sub></code> first if you want to take course <code>a<sub>i</sub></code>.</p>

<ul>
	<li>For example, the pair <code>[0, 1]</code>, indicates that to take course <code>0</code> you have to first take course <code>1</code>.</li>
</ul>

<p>Return <code>true</code> if you can finish all courses. Otherwise, return <code>false</code>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> numCourses = 2, prerequisites = [[1,0]]
<strong>Output:</strong> true
<strong>Explanation:</strong> There are a total of 2 courses to take. 
To take course 1 you should have finished course 0. So it is possible.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> numCourses = 2, prerequisites = [[1,0],[0,1]]
<strong>Output:</strong> false
<strong>Explanation:</strong> There are a total of 2 courses to take. 
To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= numCourses &lt;= 2000</code>
- <code>0 &lt;= prerequisites.length &lt;= 5000</code>
- <code>prerequisites[i].length == 2</code>
- <code>0 &lt;= a<sub>i</sub>, b<sub>i</sub> &lt; numCourses</code>
- All the pairs prerequisites[i] are <strong>unique</strong>.

## Solution

```py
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








        
```

[View on LeetCode](https://leetcode.com/problems/course-schedule/)
