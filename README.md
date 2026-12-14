# Snowflake + dbt + Airflow: Orders Analytics Pipeline

A small, end-to-end ELT project: raw data in Snowflake, transformed with dbt
(staging -> marts, tests, docs), orchestrated by an Apache Airflow DAG.

## Architecture
```
SNOWFLAKE_SAMPLE_DATA -> RAW (Snowflake) -> dbt staging (views) -> dbt marts (tables)
                                     ^ orchestrated daily by Airflow (Docker)
```

## What it demonstrates
- dbt layering: sources, staging views, dimension/fact/mart tables
- Incremental `fct_orders` with Snowflake `MERGE` strategy
- Data quality: generic tests (unique, not_null, relationships, accepted_values) and a singular test
- Airflow DAG: run -> test gating per layer, retries, docs generation
- Snowflake hygiene: dedicated role, XSMALL warehouse with auto-suspend, resource monitor for cost control

## Setup
1. Run `snowflake/setup.sql` in a Snowflake worksheet (edit your username).
2. `cp .env.example .env` and fill in credentials.
3. `docker compose up --build` then open http://localhost:8080
   (the standalone admin password is printed in the container logs).
4. Trigger the `dbt_snowflake_pipeline` DAG.

Run dbt without Airflow:
```
cd dbt_project
export $(cat ../.env | xargs)
dbt run --profiles-dir . && dbt test --profiles-dir .
dbt docs generate --profiles-dir . && dbt docs serve --profiles-dir .
```

## Ideas to extend
- Add a Snowpipe/S3 ingestion step for the raw layer
- Add a dbt snapshot (SCD2) on customers
- Add CI with `dbt build --select state:modified+`

## Running without Docker
1. dbt only (Windows/Mac/Linux): `pip install dbt-snowflake`, set the three env vars, then `dbt run`/`dbt test` from `dbt_project/`.
2. Airflow (Linux/WSL2/GitHub Codespaces):
```
python -m venv venv && source venv/bin/activate
pip install dbt-snowflake
pip install "apache-airflow==2.10.5" --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-2.10.5/constraints-3.11.txt"
export AIRFLOW_HOME=$PWD/airflow_home AIRFLOW__CORE__DAGS_FOLDER=$PWD/dags AIRFLOW__CORE__LOAD_EXAMPLES=false
export DBT_BIN=$(which dbt) DBT_PROJECT_DIR=$PWD/dbt_project
export $(cat .env | xargs)
airflow standalone
```
