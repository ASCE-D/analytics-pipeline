-- analytics/monthly_new_customers.sql

select
  date_trunc('month', created_at) as month,
  count(distinct customer_id) as new_customers
from {{ ref('dim_customers') }}
group by 1
order by 1
