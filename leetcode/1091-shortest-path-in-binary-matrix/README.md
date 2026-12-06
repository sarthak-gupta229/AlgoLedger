# 1091. Shortest Path in Binary Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 214 ms |
| Memory | 20.1 MB |
| Submission Date | 2026-12-06T18:57:11.730Z |
| Platform | leetcode |

## Problem Statement

<p>Given an <code>n x n</code> binary matrix <code>grid</code>, return <em>the length of the shortest <strong>clear path</strong> in the matrix</em>. If there is no clear path, return <code>-1</code>.</p>

<p>A <strong>clear path</strong> in a binary matrix is a path from the <strong>top-left</strong> cell (i.e., <code>(0, 0)</code>) to the <strong>bottom-right</strong> cell (i.e., <code>(n - 1, n - 1)</code>) such that:</p>

<ul>
	<li>All the visited cells of the path are <code>0</code>.</li>
	<li>All the adjacent cells of the path are <strong>8-directionally</strong> connected (i.e., they are different and they share an edge or a corner).</li>
</ul>

<p>The <strong>length of a clear path</strong> is the number of visited cells of this path.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/18/example1_1.png" style="width: 500px; height: 234px;" />
<pre>
<strong>Input:</strong> grid = [[0,1],[1,0]]
<strong>Output:</strong> 2
</pre>

<p>
```

**Example 2:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/18/example2_1.png" style="height: 216px; width: 500px;" />
<pre>
<strong>Input:</strong> grid = [[0,0,0],[1,1,0],[1,1,0]]
<strong>Output:</strong> 4
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> grid = [[1,0,0],[1,1,0],[1,1,0]]
<strong>Output:</strong> -1
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>n == grid.length</code>
- <code>n == grid[i].length</code>
- <code>1 &lt;= n &lt;= 100</code>
- <code>grid[i][j] is 0 or 1</code>

## Solution

```py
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




        
```

[View on LeetCode](https://leetcode.com/problems/shortest-path-in-binary-matrix/)
