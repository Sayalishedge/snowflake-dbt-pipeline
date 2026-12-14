{{ config(materialized='incremental', unique_key='order_id', incremental_strategy='merge') }}

select
    order_id,
    customer_id,
    order_status,
    total_price,
    order_date,
    date_trunc('month', order_date) as order_month,
    current_timestamp()             as dbt_loaded_at
from {{ ref('stg_orders') }}

{% if is_incremental() %}
-- only reprocess recent data; merge on order_id handles late updates
where order_date >= (select dateadd('day', -7, max(order_date)) from {{ this }})
{% endif %}
