# 210. Course Schedule II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Graph_Theory-blue) ![Topic](https://img.shields.io/badge/Topic-Topological_Sort-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 4 ms |
| Memory | 20.1 MB |
| Submission Date | 2026-12-05T19:07:24.843Z |
| Platform | leetcode |

## Problem Statement

<p>There are a total of <code>numCourses</code> courses you have to take, labeled from <code>0</code> to <code>numCourses - 1</code>. You are given an array <code>prerequisites</code> where <code>prerequisites[i] = [a<sub>i</sub>, b<sub>i</sub>]</code> indicates that you <strong>must</strong> take course <code>b<sub>i</sub></code> first if you want to take course <code>a<sub>i</sub></code>.</p>

<ul>
	<li>For example, the pair <code>[0, 1]</code>, indicates that to take course <code>0</code> you have to first take course <code>1</code>.</li>
</ul>

<p>Return <em>the ordering of courses you should take to finish all courses</em>. If there are many valid answers, return <strong>any</strong> of them. If it is impossible to finish all courses, return <strong>an empty array</strong>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> numCourses = 2, prerequisites = [[1,0]]
<strong>Output:</strong> [0,1]
<strong>Explanation:</strong> There are a total of 2 courses to take. To take course 1 you should have finished course 0. So the correct course order is [0,1].
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
<strong>Output:</strong> [0,2,1,3]
<strong>Explanation:</strong> There are a total of 4 courses to take. To take course 3 you should have finished both courses 1 and 2. Both courses 1 and 2 should be taken after you finished course 0.
So one correct course order is [0,1,2,3]. Another correct ordering is [0,2,1,3].
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> numCourses = 1, prerequisites = []
<strong>Output:</strong> [0]
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= numCourses &lt;= 2000</code>
- <code>0 &lt;= prerequisites.length &lt;= numCourses * (numCourses - 1)</code>
- <code>prerequisites[i].length == 2</code>
- <code>0 &lt;= a<sub>i</sub>, b<sub>i</sub> &lt; numCourses</code>
- <code>a<sub>i</sub> != b<sub>i</sub></code>
- All the pairs <code>[a<sub>i</sub>, b<sub>i</sub>]</code> are <strong>distinct</strong>.

## Solution

```py
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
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
            return ans[::-1]
        else:
            return []
```

[View on LeetCode](https://leetcode.com/problems/course-schedule-ii/)
