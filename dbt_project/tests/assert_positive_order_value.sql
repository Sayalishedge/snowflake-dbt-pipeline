-- Singular test: fails if any order has a non-positive total
select order_id from {{ ref('fct_orders') }} where total_price <= 0
