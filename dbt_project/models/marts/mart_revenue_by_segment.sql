select
    f.order_month,
    d.market_segment,
    d.nation_name,
    count(*)           as order_count,
    sum(f.total_price) as revenue
from {{ ref('fct_orders') }} f
join {{ ref('dim_customers') }} d using (customer_id)
group by 1, 2, 3
