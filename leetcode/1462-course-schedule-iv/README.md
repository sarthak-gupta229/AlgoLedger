# 1462. Course Schedule IV

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Graph_Theory-blue) ![Topic](https://img.shields.io/badge/Topic-Topological_Sort-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 1 ms |
| Memory | 19.3 MB |
| Submission Date | 2026-12-07T10:40:26.622Z |
| Platform | leetcode |

## Problem Statement

<p>There are a total of <code>numCourses</code> courses you have to take, labeled from <code>0</code> to <code>numCourses - 1</code>. You are given an array <code>prerequisites</code> where <code>prerequisites[i] = [a<sub>i</sub>, b<sub>i</sub>]</code> indicates that you <strong>must</strong> take course <code>a<sub>i</sub></code> first if you want to take course <code>b<sub>i</sub></code>.</p>

<ul>
	<li>For example, the pair <code>[0, 1]</code> indicates that you have to take course <code>0</code> before you can take course <code>1</code>.</li>
</ul>

<p>Prerequisites can also be <strong>indirect</strong>. If course <code>a</code> is a prerequisite of course <code>b</code>, and course <code>b</code> is a prerequisite of course <code>c</code>, then course <code>a</code> is a prerequisite of course <code>c</code>.</p>

<p>You are also given an array <code>queries</code> where <code>queries[j] = [u<sub>j</sub>, v<sub>j</sub>]</code>. For the <code>j<sup>th</sup></code> query, you should answer whether course <code>u<sub>j</sub></code> is a prerequisite of course <code>v<sub>j</sub></code> or not.</p>

<p>Return <i>a boolean array </i><code>answer</code><i>, where </i><code>answer[j]</code><i> is the answer to the </i><code>j<sup>th</sup></code><i> query.</i></p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/05/01/courses4-1-graph.jpg" style="width: 222px; height: 62px;" />
<pre>
<strong>Input:</strong> numCourses = 2, prerequisites = [[1,0]], queries = [[0,1],[1,0]]
<strong>Output:</strong> [false,true]
<strong>Explanation:</strong> The pair [1, 0] indicates that you have to take course 1 before you can take course 0.
Course 0 is not a prerequisite of course 1, but the opposite is true.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> numCourses = 2, prerequisites = [], queries = [[1,0],[0,1]]
<strong>Output:</strong> [false,false]
<strong>Explanation:</strong> There are no prerequisites, and each course is independent.
</pre>

<p>
```

**Example 3:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/05/01/courses4-3-graph.jpg" style="width: 222px; height: 222px;" />
<pre>
<strong>Input:</strong> numCourses = 3, prerequisites = [[1,2],[1,0],[2,0]], queries = [[1,0],[1,2]]
<strong>Output:</strong> [true,true]
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>2 &lt;= numCourses &lt;= 100</code>
- <code>0 &lt;= prerequisites.length &lt;= (numCourses * (numCourses - 1) / 2)</code>
- <code>prerequisites[i].length == 2</code>
- <code>0 &lt;= a<sub>i</sub>, b<sub>i</sub> &lt;= numCourses - 1</code>
- <code>a<sub>i</sub> != b<sub>i</sub></code>
- All the pairs <code>[a<sub>i</sub>, b<sub>i</sub>]</code> are <strong>unique</strong>.
- The prerequisites graph has no cycles.
- <code>1 &lt;= queries.length &lt;= 10<sup>4</sup></code>
- <code>0 &lt;= u<sub>i</sub>, v<sub>i</sub> &lt;= numCourses - 1</code>
- <code>u<sub>i</sub> != v<sub>i</sub></code>

## Solution

```py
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





            
```

[View on LeetCode](https://leetcode.com/problems/course-schedule-iv/)
