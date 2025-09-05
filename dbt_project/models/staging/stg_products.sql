select
  product_id,
  product_name,
  category_id,
  price::numeric as price,
  created_at::timestamp as created_at
from {{ source('raw', 'products') }}
where product_id is not null
