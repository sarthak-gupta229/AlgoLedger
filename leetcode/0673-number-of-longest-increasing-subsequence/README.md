# 673. Number of Longest Increasing Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Binary_Indexed_Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Segment_Tree-blue) ![Topic](https://img.shields.io/badge/Topic-Longest_Increasing_Subsequence-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 8037 ms |
| Memory | 554 MB |
| Submission Date | 2026-12-08T11:50:19.970Z |
| Platform | leetcode |

## Problem Statement

<p>Given an integer array&nbsp;<code>nums</code>, return <em>the number of longest increasing subsequences.</em></p>

<p><strong>Notice</strong> that the sequence has to be <strong>strictly</strong> increasing.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> nums = [1,3,5,4,7]
<strong>Output:</strong> 2
<strong>Explanation:</strong> The two longest increasing subsequences are [1, 3, 4, 7] and [1, 3, 5, 7].
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> nums = [2,2,2,2,2]
<strong>Output:</strong> 5
<strong>Explanation:</strong> The length of the longest increasing subsequence is 1, and there are 5 increasing subsequences of length 1, so output 5.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= nums.length &lt;= 2000</code>
- <code>-10<sup>6</sup> &lt;= nums[i] &lt;= 10<sup>6</sup></code>
- The answer is guaranteed to fit inside a 32-bit integer.

## Solution

```py
import sys 
sys.setrecursionlimit(200000)
class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        n=len(nums)
        dp = [[-1 for _ in range(n+1)] for _ in range(n)]
        
        def f(i,prev):
            if i==n:
                return (0,1)
            if dp[i][prev+1]!=-1:
                return dp[i][prev+1]
            not_picklen,notpick_count=f(i+1,prev)

            pick_len=0
            pick_count=0
            if prev==-1 or nums[i]>nums[prev]:
                pick_len,pick_count=f(i+1,i)
                pick_len+=1

            if (pick_len>not_picklen):
                ans=(pick_len,pick_count)
            elif (pick_len<not_picklen):
                ans=(not_picklen,notpick_count)
            else:
                ans=(pick_len,pick_count+notpick_count)
            dp[i][prev+1]=ans 
            return dp[i][prev+1]
        if n == 0:
            return 0
        
        leng,count=f(0,-1)
        return count
            
```

[View on LeetCode](https://leetcode.com/problems/number-of-longest-increasing-subsequence/)
