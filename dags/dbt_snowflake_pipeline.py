import os
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

# Configurable so the DAG works in Docker, WSL or Codespaces
DBT = os.getenv("DBT_BIN", "/home/airflow/dbt_venv/bin/dbt")
PROJECT_DIR = os.getenv("DBT_PROJECT_DIR", "/opt/airflow/dbt_project")
RUN = f"cd {PROJECT_DIR} && {DBT} {{cmd}} --profiles-dir ."

default_args = {
    "owner": "data-eng",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="dbt_snowflake_pipeline",
    description="Daily Snowflake transformations with dbt: staging -> tests -> marts -> tests -> docs",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["dbt", "snowflake"],
) as dag:

    run_staging = BashOperator(
        task_id="dbt_run_staging",
        bash_command=RUN.format(cmd="run --select staging"),
    )
    test_staging = BashOperator(
        task_id="dbt_test_staging",
        bash_command=RUN.format(cmd="test --select staging"),
    )
    run_marts = BashOperator(
        task_id="dbt_run_marts",
        bash_command=RUN.format(cmd="run --select marts"),
    )
    test_marts = BashOperator(
        task_id="dbt_test_marts",
        bash_command=RUN.format(cmd="test --select marts"),
    )
    docs = BashOperator(
        task_id="dbt_docs_generate",
        bash_command=RUN.format(cmd="docs generate"),
    )

    run_staging >> test_staging >> run_marts >> test_marts >> docs
