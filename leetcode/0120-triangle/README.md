# 120. Triangle

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 20 ms |
| Memory | 21.6 MB |
| Submission Date | 2026-12-01T06:13:55.124Z |
| Platform | leetcode |

## Problem Statement

<p>Given a <code>triangle</code> array, return <em>the minimum path sum from top to bottom</em>.</p>

<p>For each step, you may move to an adjacent number of the row below. More formally, if you are on index <code>i</code> on the current row, you may move to either index <code>i</code> or index <code>i + 1</code> on the next row.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
<strong>Output:</strong> 11
<strong>Explanation:</strong> The triangle looks like:
   <u>2</u>
  <u>3</u> 4
 6 <u>5</u> 7
4 <u>1</u> 8 3
The minimum path sum from top to bottom is 2 + 3 + 5 + 1 = 11 (underlined above).
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> triangle = [[-10]]
<strong>Output:</strong> -10
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= triangle.length &lt;= 200</code>
- <code>triangle[0].length == 1</code>
- <code>triangle[i].length == triangle[i - 1].length + 1</code>
- <code>-10<sup>4</sup> &lt;= triangle[i][j] &lt;= 10<sup>4</sup></code>

## Solution

```py
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n=len(triangle)
        m=len(triangle[0])
        dp=[[float('inf') for _ in range(n)]for _ in range(n)]
        def f(i,j):
            if i==n-1:
                return triangle[i][j]
            if dp[i][j]!=float('inf'): 
                return dp[i][j]
            down=triangle[i][j]+f(i+1,j)
            diagnal=triangle[i][j]+f(i+1,j+1)
            dp[i][j]=min(diagnal,down)
            return dp[i][j]
        return f(0,0)


        
```

[View on LeetCode](https://leetcode.com/problems/triangle/)
