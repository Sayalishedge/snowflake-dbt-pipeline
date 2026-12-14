select
    c.customer_id,
    c.customer_name,
    c.market_segment,
    c.account_balance,
    n.nation_name
from {{ ref('stg_customers') }} c
left join {{ ref('stg_nations') }} n using (nation_id)
