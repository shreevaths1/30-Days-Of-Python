-- 1. Number each customer's invoices from oldest to newest. Return CustomerId, InvoiceId, InvoiceDate and the number.
-- Check: the number restarts at 1 for each customer.

with customer_invoices as (
select A.customer_id,concat(first_name,' ',last_name) as name,invoice_id,invoice_date from invoice A
inner join customer B
on A.customer_id = B.customer_id)

select customer_id,invoice_id,invoice_date,
rank() over (
partition by customer_id
order by invoice_date) as number
from customer_invoices

-- 2. Return only the most recent invoice for every customer.
-- Check: one row per customer. Use a CTE or subquery, since you can't filter on a window function in WHERE.

with customer_invoices as (
select A.customer_id,concat(first_name,' ',last_name) as name,invoice_id,invoice_date from invoice A
inner join customer B
on A.customer_id = B.customer_id),

ranked_invoices as (
select customer_id,invoice_id,invoice_date,
rank() over (
partition by customer_id
order by invoice_date) as number
from customer_invoices)

select * from ranked_invoices where number = 1;

-- 3. Rank customers by total spend within each country, showing ROW_NUMBER, RANK and DENSE_RANK side by side.
-- Check: you can explain what each one does when two customers tie.

with customer_spend as (
select B.billing_country as country,A.customer_id,sum(B.total) as total_spend from customer A
inner join invoice B on A.customer_id = B.customer_id
group by A.customer_id,B.billing_country
order by B.billing_country,total_spend
)

select *,
row_number() over (partition by country order by total_spend),
rank() over (partition by country order by total_spend),
dense_rank() over (partition by country order by total_spend)
from customer_spend;

-- 4. Find the top 3 tracks by revenue (UnitPrice * Quantity) in each genre.
--    Check: at most 3 rows per genre. Say which function you chose when two tracks tie, and why.
with track_info as (
select A.track_id,A.genre_id,sum(B.unit_price * B.quantity) as revenue from track A inner join invoice_line B
on A.track_id = B.track_id
group by A.track_id,A.genre_id
order by A.track_id,A.genre_id
),

ranked as (
select *,row_number() over (partition by genre_id order by revenue desc,track_id)
from track_info)

select * from ranked where row_number in (1,2,3) 

-- 5. Show monthly revenue with the previous month's revenue and the month-over-month change (and % change) using LAG.
--    Check: the first month has a NULL previous value, not an error.
with invoice_info as (
select invoice_date,extract(month from invoice_date) as month, (unit_price * quantity) as revenue from invoice A inner join invoice_line B
on A.invoice_id = B.invoice_id
),

revenue_by_month as (
select month,sum(revenue) as total_revenue from invoice_info
group by month),

mom_revenue as (
select *,lag(total_revenue,1) over (order by month) as previous_revenue from revenue_by_month
order by month)

select *,(total_revenue - previous_revenue) as change_in_rev,round(((total_revenue - previous_revenue)/(total_revenue)) * 100,2) as per_change from mom_revenue

-- 6. Show cumulative revenue by month, and a second version that restarts every year.
--    Check: the last row of each year matches that year's total from a plain GROUP BY.
with invoice_info as (
    select invoice_date,extract(year from invoice_date) as year,extract(month from invoice_date) as month,(unit_price * quantity) as revenue 
    from invoice A inner join invoice_line B on A.invoice_id = B.invoice_id
),

year_month_revenue as (
    select year,month,sum(revenue) as monthly_revenue
    from invoice_info 
    group by year,month
    order by year,month
),

cum_revenue as (
    select *,sum(monthly_revenue) over (order by year,month) as cum_revenue,
    sum(monthly_revenue) over 
    (PARTITION BY year order by year,month) as cum_revenue_year
    from year_month_revenue
)

select * from cum_revenue;


-- 7. Show a 3-month moving average of revenue.
--    Check: use ROWS BETWEEN 2 PRECEDING AND CURRENT ROW, and say what the first two months show.
-- First two months show 35.64 and 73.26
with invoice_info as (
    select invoice_date,extract(year from invoice_date) as year,extract(month from invoice_date) as month,(unit_price * quantity) as revenue 
    from invoice A inner join invoice_line B on A.invoice_id = B.invoice_id
),

year_month_revenue as (
    select year,month,sum(revenue) as monthly_revenue
    from invoice_info 
    group by year,month
    order by year,month
),

cum_revenue as (
    select *,sum(monthly_revenue) over (order by year,month rows between 2 preceding and current row) as cum_revenue
    from year_month_revenue
)

select * from cum_revenue;


-- 8. For each customer, show their spend as a percentage of their country's total, without a join back to a GROUP BY.
--    Check: percentages within a country sum to 100.
with cust_invoice_info as (
    select A.customer_id,country,total from customer A inner join invoice B
    on A.customer_id = B.customer_id
),

spend_info as (
select customer_id,country,sum(total) over (PARTITION BY customer_id,country) as customer_spend,
sum(total) over (PARTITION BY country)  as country_total
from cust_invoice_info)

select distinct customer_id,country,round((customer_spend/country_total)*100,2) as spend_percent
from spend_info;


-- 9. For each customer, show the days between consecutive invoices (LAG on the date, then a date difference), 
-- then list customers whose average gap is under 60 days.
--    Check: a customer with one invoice has no gap and should not break the query.
with cust_invoice_info as (
    select customer_id,invoice_id,invoice_date from invoice
),

prev_invoice as (
select *,lag(invoice_date,1) over (PARTITION BY customer_id order by customer_id,invoice_date) as prev_date 
from cust_invoice_info),

diff_date as (
select customer_id,invoice_date,prev_date,extract(day from (invoice_date - prev_date)) as date_diff
from prev_invoice)


select customer_id,round(AVG(date_diff),2) as average_date_diff
from diff_date
group by customer_id
having AVG(date_diff) < 250;


-- 10. Find the second-highest-spending customer in each country. Do it with ROW_NUMBER, then with DENSE_RANK.
--     Check: explain which one you would use for "the second-highest spender" and what each does with ties.
with cust_invoice_info as (
    select country,A.customer_id,sum(total) as spend from customer A inner join invoice B
    on A.customer_id = B.customer_id
    group by country,A.customer_id
    order by country,A.customer_id
)

select *,ROW_NUMBER() over (PARTITION BY country order by spend desc,customer_id),
DENSE_RANK() over (PARTITION BY country order by spend desc)
from cust_invoice_info;

-- I would use row_number to if we want a single "second highest spender" no matter if there are ties or not
-- NOTE: If you want a deterministic result, add a secondary sorting condition:
-- ROW_NUMBER() OVER (
--     PARTITION BY country
--     ORDER BY spend DESC, customer_id
-- )