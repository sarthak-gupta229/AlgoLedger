-- Runtime: 773 ms
-- Memory: 0B

-- Write your PostgreSQL query statement below
with ranking as (SELECT product_id,year,price,quantity,
    RANK() over (partition by product_id order by year asc) as rank 
FROM Sales
)

SELECT 
    product_id,
    year AS first_year,
    quantity,
    price
FROM ranking
WHERE rank = 1;


