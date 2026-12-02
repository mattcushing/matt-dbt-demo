# matt-dbt-demo
I am teaching myself DBT!!!

A demo project for exploring data transformation with [dbt](https://www.getdbt.com/).

## Getting started

1. Install dbt and the adapter for your data platform.
2. Configure your connection in your local `profiles.yml` file.
3. Run `dbt debug` to validate your connection.
4. Run `dbt run` to build your models and `dbt test` to test them.

Do not commit credentials or secrets. Keep your local dbt profile out of version control.

## Setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
