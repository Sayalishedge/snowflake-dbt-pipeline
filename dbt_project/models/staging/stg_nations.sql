select
    n_nationkey as nation_id,
    n_name      as nation_name
from {{ source('raw', 'nation') }}
