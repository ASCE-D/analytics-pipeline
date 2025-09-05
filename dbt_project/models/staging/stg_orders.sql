select
  order_id,
  customer_id,
  order_date::date as order_date,
  status,
  total_amount::numeric as total_amount
from {{ source('raw', 'orders') }}
where order_id is not null
