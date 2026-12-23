-- One row per transaction, typed and renamed. No business logic here.
select
    txn_id,
    cast(txn_time as timestamp)       as txn_at,
    cast(txn_time as date)            as txn_date,
    customer_id,
    customer_city,
    item_id,
    category,
    cast(quantity as integer)         as quantity,
    cast(unit_price as numeric(12,2)) as unit_price,
    cast(amount as numeric(14,2))     as amount,
    status,
    channel,
    loaded_at
from {{ source('raw', 'transactions') }}
