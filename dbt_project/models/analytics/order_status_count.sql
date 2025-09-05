-- analytics/order_status_counts.sql

select
  status,
  count(distinct order_id) as orders_count
from {{ ref('fct_orders') }}
group by 1
order by orders_count desc
