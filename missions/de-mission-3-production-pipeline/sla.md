# Service level

- The revenue dashboard reads `analytics_marts.fct_daily_revenue`. It must be fresh by **07:00 IST** every day.
- If the pipeline fails, the on-call data engineer gets an alert by **02:30 IST** with: what failed, which file, which check, and the runbook link.
- Bad data must never reach the dashboard. A late dashboard is better than a wrong one.
- Backfills must not double count. Any day can be rerun at any time.
