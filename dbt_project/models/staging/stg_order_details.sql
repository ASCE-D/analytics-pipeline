select
  order_detail_id,
  order_id,
  product_id,
  quantity::int as quantity,
  unit_price::numeric as unit_price
from {{ source('raw', 'order_details') }}
where order_detail_id is not null
