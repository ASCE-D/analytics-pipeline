select
  p.product_id,
  p.product_name,
  p.category_id,
  c.category_name,
  p.price,
  p.created_at
from {{ ref('stg_products') }} p
left join {{ ref('stg_categories') }} c
  on p.category_id = c.category_id
