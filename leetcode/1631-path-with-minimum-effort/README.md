# 1631. Path With Minimum Effort

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Union--Find-blue) ![Topic](https://img.shields.io/badge/Topic-Heap_(Priority_Queue)-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Topic](https://img.shields.io/badge/Topic-Dijkstra's_Algorithm-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 277 ms |
| Memory | 20.8 MB |
| Submission Date | 2026-12-06T19:25:56.957Z |
| Platform | leetcode |

## Problem Statement

<p>You are a hiker preparing for an upcoming hike. You are given <code>heights</code>, a 2D array of size <code>rows x columns</code>, where <code>heights[row][col]</code> represents the height of cell <code>(row, col)</code>. You are situated in the top-left cell, <code>(0, 0)</code>, and you hope to travel to the bottom-right cell, <code>(rows-1, columns-1)</code> (i.e.,&nbsp;<strong>0-indexed</strong>). You can move <strong>up</strong>, <strong>down</strong>, <strong>left</strong>, or <strong>right</strong>, and you wish to find a route that requires the minimum <strong>effort</strong>.</p>

<p>A route&#39;s <strong>effort</strong> is the <strong>maximum absolute difference</strong><strong> </strong>in heights between two consecutive cells of the route.</p>

<p>Return <em>the minimum <strong>effort</strong> required to travel from the top-left cell to the bottom-right cell.</em></p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<p><img alt="" src="https://assets.leetcode.com/uploads/2020/10/04/ex1.png" style="width: 300px; height: 300px;" /></p>

<pre>
<strong>Input:</strong> heights = [[1,2,2],[3,8,2],[5,3,5]]
<strong>Output:</strong> 2
<strong>Explanation:</strong> The route of [1,3,5,3,5] has a maximum absolute difference of 2 in consecutive cells.
This is better than the route of [1,2,2,2,5], where the maximum absolute difference is 3.
</pre>

<p>
```

**Example 2:**

```
</p>

<p><img alt="" src="https://assets.leetcode.com/uploads/2020/10/04/ex2.png" style="width: 300px; height: 300px;" /></p>

<pre>
<strong>Input:</strong> heights = [[1,2,3],[3,8,4],[5,3,5]]
<strong>Output:</strong> 1
<strong>Explanation:</strong> The route of [1,2,3,4,5] has a maximum absolute difference of 1 in consecutive cells, which is better than route [1,3,5,3,5].
</pre>

<p>
```

**Example 3:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2020/10/04/ex3.png" style="width: 300px; height: 300px;" />
<pre>
<strong>Input:</strong> heights = [[1,2,1,1,1],[1,2,1,2,1],[1,2,1,2,1],[1,2,1,2,1],[1,1,1,2,1]]
<strong>Output:</strong> 0
<strong>Explanation:</strong> This route does not require any effort.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>rows == heights.length</code>
- <code>columns == heights[i].length</code>
- <code>1 &lt;= rows, columns &lt;= 100</code>
- <code>1 &lt;= heights[i][j] &lt;= 10<sup>6</sup></code>

## Solution

```py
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
        
        
```

[View on LeetCode](https://leetcode.com/problems/path-with-minimum-effort/)
