-- Runtime: 270 ms
-- Memory: 0B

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
