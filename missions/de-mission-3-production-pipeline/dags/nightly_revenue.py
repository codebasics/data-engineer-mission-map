"""Nightly revenue pipeline: ingest -> dbt build -> publish. Runs at 01:30 IST.

TODO:
  * retries=2 with a 5 minute delay on every task
  * an on_failure_callback that sends a clear alert (Slack webhook, email, or a log line to start):
    which task, which date, which check, and the runbook link in the README
  * handle ingest exit code 2 (duplicate file): skip downstream tasks instead of failing
  * catchup so you can backfill: airflow dags backfill nightly_revenue -s 2026-11-01 -e 2026-11-15
"""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

PROJECT = "/opt/project"

with DAG(
    dag_id="nightly_revenue",
    start_date=datetime(2026, 11, 1),
    end_date=datetime(2026, 11, 15),   # midnight, so the 14 November run at 20:00 is included
    schedule="0 20 * * *",          # 20:00 UTC = 01:30 IST
    catchup=False,                  # TODO: True when you are ready to backfill
    default_args={"retries": 0},    # TODO
    tags=["mission3"],
) as dag:
    ingest = BashOperator(task_id="ingest", bash_command=f"cd {PROJECT} && python src/ingest.py --date {{{{ ds }}}}")
    dbt_build = BashOperator(task_id="dbt_build", bash_command=f"cd {PROJECT}/dbt && dbt build --profiles-dir .")
    # TODO: a publish task that only runs when every test passed, and a freshness check (dbt source freshness)
    ingest >> dbt_build
