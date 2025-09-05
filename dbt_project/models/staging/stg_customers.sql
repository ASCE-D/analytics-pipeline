select
  customer_id,
  trim(first_name) as first_name,
  trim(last_name) as last_name,
  lower(email) as email,
  phone_number,
  created_at::timestamp as created_at
from {{ source('raw', 'customers') }}
where customer_id is not null
