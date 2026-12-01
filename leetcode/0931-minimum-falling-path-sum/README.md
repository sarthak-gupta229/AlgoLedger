# 931. Minimum Falling Path Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 52 ms |
| Memory | 23.4 MB |
| Submission Date | 2026-12-01T07:05:22.333Z |
| Platform | leetcode |

## Problem Statement

<p>Given an <code>n x n</code> array of integers <code>matrix</code>, return <em>the <strong>minimum sum</strong> of any <strong>falling path</strong> through</em> <code>matrix</code>.</p>

<p>A <strong>falling path</strong> starts at any element in the first row and chooses the element in the next row that is either directly below or diagonally left/right. Specifically, the next element from position <code>(row, col)</code> will be <code>(row + 1, col - 1)</code>, <code>(row + 1, col)</code>, or <code>(row + 1, col + 1)</code>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/11/03/failing1-grid.jpg" style="width: 499px; height: 500px;" />
<pre>
<strong>Input:</strong> matrix = [[2,1,3],[6,5,4],[7,8,9]]
<strong>Output:</strong> 13
<strong>Explanation:</strong> There are two falling paths with a minimum sum as shown.
</pre>

<p>
```

**Example 2:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/11/03/failing2-grid.jpg" style="width: 164px; height: 365px;" />
<pre>
<strong>Input:</strong> matrix = [[-19,57],[-40,-5]]
<strong>Output:</strong> -59
<strong>Explanation:</strong> The falling path with a minimum sum is shown.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>n == matrix.length == matrix[i].length</code>
- <code>1 &lt;= n &lt;= 100</code>
- <code>-100 &lt;= matrix[i][j] &lt;= 100</code>

## Solution

```py
class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:



        n=len(matrix)
        dp=[[None for _ in range(n)]for _ in range(n)]
        def f(i,j):
            if j<0 or j>=n:
                return float("inf")
            if i==n-1:
                return matrix[i][j]
     
            if dp[i][j] is not None:
                return dp[i][j]
            down=matrix[i][j]+f(i+1,j)
            diagnolLeft=matrix[i][j]+f(i+1,j+1)
            diagnolRight=matrix[i][j]+f(i+1,j-1)
            dp[i][j]=min(down,diagnolLeft,diagnolRight)
            return dp[i][j]
        mini=float("inf")
        for c in range(0,n):
            mini=min(mini,f(0,c))
        return mini






        
```

[View on LeetCode](https://leetcode.com/problems/minimum-falling-path-sum/)
