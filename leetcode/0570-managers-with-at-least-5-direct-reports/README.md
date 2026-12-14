# 570. Managers with at Least 5 Direct Reports

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Database-blue) ![Language](https://img.shields.io/badge/Language-postgresql-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 270 ms |
| Memory | 0B |
| Submission Date | 2026-12-14T17:49:43.889Z |
| Platform | leetcode |

## Problem Statement

<p>Table: <code>Employee</code></p>

<pre>
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| id          | int     |
| name        | varchar |
| department  | varchar |
| managerId   | int     |
+-------------+---------+
id is the primary key (column with unique values) for this table.
Each row of this table indicates the name of an employee, their department, and the id of their manager.
If managerId is null, then the employee does not have a manager.
No employee will be the manager of themself.
</pre>

<p>&nbsp;</p>

<p>Write a solution to find managers with at least <strong>five direct reports</strong>.</p>

<p>Return the result table in <strong>any order</strong>.</p>

<p>The result format is in the following example.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>

<pre>
<strong>Input:</strong> 
Employee table:
+-----+-------+------------+-----------+
| id  | name  | department | managerId |
+-----+-------+------------+-----------+
| 101 | John  | A          | null      |
| 102 | Dan   | A          | 101       |
| 103 | James | A          | 101       |
| 104 | Amy   | A          | 101       |
| 105 | Anne  | A          | 101       |
| 106 | Ron   | B          | 101       |
+-----+-------+------------+-----------+
<strong>Output:</strong> 
+------+
| name |
+------+
| John |
+------+
</pre>
```

## Constraints

_No constraints provided._

## Solution

```sql
-- Write your PostgreSQL query statement belows
with report as (SELECT e.managerId,count(e.id) as reports
FROM Employee e
LEFT JOIN Employee m
ON e.managerId=m.id
group by e.managerId,m.name
having count(e.id)>=5
)

select name
from Employee
where id in (
    select managerid
    from report
)

```

[View on LeetCode](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/)
