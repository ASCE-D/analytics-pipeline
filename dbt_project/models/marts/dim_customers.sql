select
  customer_id,
  first_name,
  last_name,
  email,
  phone_number,
  created_at
from {{ ref('stg_customers') }}
