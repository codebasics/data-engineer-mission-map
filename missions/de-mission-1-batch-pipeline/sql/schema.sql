-- The warehouse. Safe to run many times.
CREATE TABLE IF NOT EXISTS dim_date (
    date_key     INT PRIMARY KEY,          -- 20261103
    full_date    DATE NOT NULL,
    day_of_week  TEXT NOT NULL,
    week_of_year INT NOT NULL,
    month        INT NOT NULL,
    year         INT NOT NULL
);
INSERT INTO dim_date
SELECT to_char(d, 'YYYYMMDD')::int, d, to_char(d, 'Dy'), extract(week FROM d), extract(month FROM d), extract(year FROM d)
FROM generate_series('2026-01-01'::date, '2027-12-31'::date, '1 day') d
ON CONFLICT DO NOTHING;

-- TODO: dim_item (item_id, item_name, category, list_price)
-- TODO: dim_customer with SCD Type 2: customer_key (surrogate), customer_id, name, city, region, segment,
--       valid_from, valid_to, is_current
-- TODO: fact_transaction: txn_id (unique), date_key, customer_key, item_id, quantity, unit_price, amount,
--       status, channel, source_file, loaded_at. Pick the grain and write it as a comment here.
-- TODO: quarantine_transaction: the raw columns as text, reason, run_date
