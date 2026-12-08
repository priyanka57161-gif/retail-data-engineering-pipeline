
from datetime import datetime
from pathlib import Path

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

PROJECT_DIR = Path(__file__).resolve().parents[1]

with DAG(
    dag_id="retail_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["retail", "ETL", "data-engineering"]
) as dag:

    extract_transform_load = BashOperator(
        task_id="run_etl_pipeline",
        bash_command=f"cd {PROJECT_DIR} && python src/etl_pipeline.py"
    )

    validate_data = BashOperator(
        task_id="validate_retail_data",
        bash_command=f"cd {PROJECT_DIR} && python src/data_validation.py"
    )

    extract_transform_load >> validate_data
