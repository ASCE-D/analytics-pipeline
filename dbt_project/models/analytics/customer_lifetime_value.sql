-- analytics/customer_lifetime_value.sql

select
  customer_id,
  sum(line_total) as total_spent,
  count(distinct order_id) as total_orders
from {{ ref('fct_orders') }}
group by 1
order by total_spent desc
