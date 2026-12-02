# 1143. Longest Common Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Topic](https://img.shields.io/badge/Topic-Longest_Common_Subsequence-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 572 ms |
| Memory | 45.2 MB |
| Submission Date | 2026-12-02T07:31:14.726Z |
| Platform | leetcode |

## Problem Statement

<p>Given two strings <code>text1</code> and <code>text2</code>, return <em>the length of their longest <strong>common subsequence</strong>. </em>If there is no <strong>common subsequence</strong>, return <code>0</code>.</p>

<p>A <strong>subsequence</strong> of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.</p>

<ul>
	<li>For example, <code>&quot;ace&quot;</code> is a subsequence of <code>&quot;abcde&quot;</code>.</li>
</ul>

<p>A <strong>common subsequence</strong> of two strings is a subsequence that is common to both strings.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> text1 = &quot;abcde&quot;, text2 = &quot;ace&quot; 
<strong>Output:</strong> 3  
<strong>Explanation:</strong> The longest common subsequence is &quot;ace&quot; and its length is 3.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> text1 = &quot;abc&quot;, text2 = &quot;abc&quot;
<strong>Output:</strong> 3
<strong>Explanation:</strong> The longest common subsequence is &quot;abc&quot; and its length is 3.
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> text1 = &quot;abc&quot;, text2 = &quot;def&quot;
<strong>Output:</strong> 0
<strong>Explanation:</strong> There is no such common subsequence, so the result is 0.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= text1.length, text2.length &lt;= 1000</code>
- <code>text1</code> and <code>text2</code> consist of only lowercase English characters.

## Solution

```py
class Solution:

    # def longestCommonSubsequence(self, text1: str, text2: str) -> int:
    #     n = len(text1)
    #     m = len(text2)
    #     dp=[[-1 for _ in range(m)]for _ in range(n)]
        
    #     def f(idx1,idx2):
    #         if idx1<0 or idx2<0:
    #             return 0
    #         if dp[idx1][idx2]!=-1:
    #             return dp[idx1][idx2]
    #         if text1[idx1]==text2[idx2]:
    #             dp[idx1][idx2]= 1+f(idx1-1,idx2-1)
    #             return dp[idx1][idx2]
    #         dp[idx1][idx2]=0+max(f(idx1-1,idx2),f(idx1,idx2-1))
    #         return dp[idx1][idx2]
    #     return f(n-1,m-1)

    #tabulation
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n=len(text1)
        m=len(text2)
        dp = [[-1 for _ in range(m+1)] for _ in range(n+1)]
        for ind2 in range (0,m+1):
            dp[0][ind2] = 0
        for ind1 in range(0,n+1) :
            dp[ind1][0]=0
        for ind1 in range(1,n+1): 
            for ind2 in range(1, m+1) :
                if text1[ind1-1]==text2[ind2-1]:
                    dp[ind1][ind2]= 1 + dp[ind1-1][ind2-1]
                else:
                    dp[ind1][ind2]= 0 + max(dp[ind1-1][ind2],dp[ind1][ind2-1])
        return dp[n][m]
```

[View on LeetCode](https://leetcode.com/problems/longest-common-subsequence/)
