FROM apache/airflow:2.10.5-python3.11
USER airflow
# dbt lives in its own venv to avoid dependency clashes with Airflow
RUN python -m venv /home/airflow/dbt_venv \
 && /home/airflow/dbt_venv/bin/pip install --no-cache-dir dbt-snowflake
