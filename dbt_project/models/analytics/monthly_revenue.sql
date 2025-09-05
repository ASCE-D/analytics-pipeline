-- analytics/monthly_revenue.sql

select
  date_trunc('month', order_date) as month,
  sum(line_total) as total_revenue
from {{ ref('fct_orders') }}
group by 1
order by 1
