-- analytics/top_selling_products.sql

select
  p.product_id,
  p.product_name,
  sum(f.quantity) as total_quantity_sold,
  sum(f.line_total) as total_revenue
from {{ ref('fct_orders') }} f
join {{ ref('dim_products') }} p on f.product_id = p.product_id
group by 1, 2
order by total_quantity_sold desc
limit 10
