select
  category_id,
  category_name
from {{ source('raw', 'categories') }}
where category_id is not null
