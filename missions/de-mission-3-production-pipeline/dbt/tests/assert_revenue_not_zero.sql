-- Singular test: fails (returns rows) when a day has completed orders but zero revenue. Catches day 9.
select txn_date, sum(amount) as revenue
from {{ ref('stg_transactions') }}
where status = 'completed'
group by txn_date
having sum(amount) = 0
