# 516. Longest Palindromic Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-String-blue) ![Topic](https://img.shields.io/badge/Topic-Dynamic_Programming-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 1649 ms |
| Memory | 101.7 MB |
| Submission Date | 2026-12-02T07:25:13.423Z |
| Platform | leetcode |

## Problem Statement

<p>Given a string <code>s</code>, find <em>the longest palindromic <strong>subsequence</strong>&#39;s length in</em> <code>s</code>.</p>

<p>A <strong>subsequence</strong> is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> s = &quot;bbbab&quot;
<strong>Output:</strong> 4
<strong>Explanation:</strong> One possible longest palindromic subsequence is &quot;bbbb&quot;.
</pre>

<p>
```

**Example 2:**

```
</p>

<pre>
<strong>Input:</strong> s = &quot;cbbd&quot;
<strong>Output:</strong> 2
<strong>Explanation:</strong> One possible longest palindromic subsequence is &quot;bb&quot;.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>1 &lt;= s.length &lt;= 1000</code>
- <code>s</code> consists only of lowercase English letters.

## Solution

```py
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        r=s[::-1]
        n=len(s)
        dp=[[-1 for _ in range(n)]for _ in range(n)]

        def f(idx1,idx2):
            if idx1<0 or idx2<0:
                return 0
            if dp[idx1][idx2]!=-1:
                return dp[idx1][idx2]
            if s[idx1]==r[idx2]:
                dp[idx1][idx2]=1+f(idx1-1,idx2-1)
                return dp[idx1][idx2]
            else:
                dp[idx1][idx2]=0+max(f(idx1-1,idx2),f(idx1,idx2-1))
            return dp[idx1][idx2]
        return f(n-1,n-1)
        
```

[View on LeetCode](https://leetcode.com/problems/longest-palindromic-subsequence/)
