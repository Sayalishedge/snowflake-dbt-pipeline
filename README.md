# Snowflake + dbt: Orders Analytics Pipeline

An end-to-end ELT project built on Snowflake and dbt. Raw order data is transformed
through staging and mart layers into analytics-ready tables, with automated data
quality tests and generated documentation.

## Architecture

```
SNOWFLAKE_SAMPLE_DATA (TPC-H)
        |  copied once by snowflake/setup.sql
        v
   RAW schema  ->  STAGING (dbt views)  ->  MARTS (dbt tables)
                                              |- dim_customers
                                              |- fct_orders (incremental, MERGE)
                                              |- mart_revenue_by_segment
```

## What it demonstrates

- **Layered dbt modelling:** sources, staging views, and dimension / fact / aggregate tables
- **Incremental loading:** `fct_orders` uses the `merge` strategy on `order_id` with a lookback window for late-arriving updates
- **Data quality:** 15 tests, including unique, not_null, relationships, accepted_values and a custom singular test
- **Documentation and lineage:** column descriptions plus a generated lineage graph
- **Snowflake hygiene:** a dedicated role, an XSMALL warehouse with auto-suspend, and a resource monitor to cap credit usage
- **Clean schema naming:** a custom `generate_schema_name` macro so models land in `STAGING` and `MARTS`

## Lineage

![dbt lineage graph](docs/lineage.png)

## Project structure

```
snowflake/setup.sql          # warehouse, role, resource monitor, raw tables
dbt_project/
  dbt_project.yml
  profiles.yml               # reads credentials from environment variables
  macros/generate_schema_name.sql
  models/
    staging/                 # stg_orders, stg_customers, stg_nations + tests
    marts/                   # dim_customers, fct_orders, mart_revenue_by_segment + tests
  tests/assert_positive_order_value.sql
```

## How to run

1. Create a Snowflake account (the free trial is enough).
2. Run `snowflake/setup.sql` in a worksheet. Replace `<YOUR_SNOWFLAKE_USER>` first.
3. Install dbt and set your credentials as environment variables:

```
pip install "dbt-core==1.10.*" "dbt-snowflake==1.10.*"

# Windows (Command Prompt)
set SNOWFLAKE_ACCOUNT=ORGNAME-ACCOUNTNAME
set SNOWFLAKE_USER=your_username
set SNOWFLAKE_PASSWORD=your_password

# macOS / Linux
export SNOWFLAKE_ACCOUNT=ORGNAME-ACCOUNTNAME
export SNOWFLAKE_USER=your_username
export SNOWFLAKE_PASSWORD='your_password'
```

4. Build, test and document:

```
cd dbt_project
dbt debug --profiles-dir .
dbt run --profiles-dir .
dbt test --profiles-dir .
dbt docs generate --profiles-dir .
dbt docs serve --profiles-dir .
```

## Possible extensions

- dbt snapshot (SCD Type 2) on customers
- Snowpipe ingestion from S3 for the raw layer
- CI that runs `dbt build` on pull requests
- Orchestration with Airflow or Snowflake tasks

## Stack

Snowflake, dbt Core 1.10, SQL, Jinja