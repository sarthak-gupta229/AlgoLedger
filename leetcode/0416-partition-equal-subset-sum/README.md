# 416. Partition Equal Subset Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Knapsack_Problem-blue) ![Topic](https://img.shields.io/badge/Topic-0--1_Knapsack-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 3216 ms |
| Memory | 178.1 MB |
| Submission Date | 2026-12-08T15:12:38.919Z |
| Platform | leetcode |

## Problem Statement

<p>Given an integer array <code>nums</code>, return <code>true</code> <em>if you can partition the array into two subsets such that the sum of the elements in both subsets is equal or </em><code>false</code><em> otherwise</em>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> nums = [1,5,11,5]
<strong>Output:</strong> true
<strong>Explanation:</strong> The array can be partitioned as [1, 5, 5] and [11].
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> nums = [1,2,3,5]
<strong>Output:</strong> false
<strong>Explanation:</strong> The array cannot be partitioned into equal sum subsets.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= nums.length &lt;= 200</code>
- <code>1 &lt;= nums[i] &lt;= 100</code>

## Solution

```py
class Solution:
    def canPartition(self, arr: list[int]) -> bool:
        n=len(arr)
        total_sum = sum(arr)
        if total_sum%2!=0:
            return False
        target=total_sum//2

        dp=[[-1 for _ in range(0,target+1)] for _ in range(0,n)]
        def f(i,total):
            if total==0:
                return True 
            if i < 0:
                return False
            
            if i == 0:
                return arr[0] == total
                
            if dp[i][total] != -1:
                return dp[i][total]
                
            not_pick=f(i-1,total)
            pick=False
            if arr[i]<=total:
                pick=f(i-1,total-arr[i])
            dp[i][total]=pick or not_pick
            return dp[i][total]
        return f(n-1,target)
        
```

[View on LeetCode](https://leetcode.com/problems/partition-equal-subset-sum/)
