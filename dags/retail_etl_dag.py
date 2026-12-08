from datetime import datetime
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="retail_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:

    extract_transform_load = BashOperator(
        task_id="run_etl_pipeline",
        bash_command="python src/etl_pipeline.py"
    )

    validate_data = BashOperator(
        task_id="validate_retail_data",
        bash_command="python src/data_validation.py"
    )

    extract_transform_load >> validate_data
