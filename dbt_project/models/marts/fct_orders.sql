select
  od.order_detail_id,
  o.order_id,
  o.order_date,
  o.status,
  o.customer_id,
  od.product_id,
  od.quantity,
  od.unit_price,
  (od.quantity * od.unit_price) as line_total,
  o.total_amount as order_total
from {{ ref('stg_order_details') }} od
join {{ ref('stg_orders') }} o
  on od.order_id = o.order_id
where o.status != 'cancelled'
