
# Retail Data Engineering Pipeline

## Project Overview
An end-to-end retail data engineering project that demonstrates data ingestion, ETL processing, data validation, SQL transformations, and automated testing.

## Technologies Used
- Python
- SQL
- PySpark
- Apache Airflow
- Snowflake
- Pandas
- Pytest
- Git and GitHub Actions

## Key Features
- Retail sales data ingestion from CSV files
- Data cleaning and transformation
- Duplicate and missing-value removal
- Data quality validation
- Sales calculations and aggregations
- PySpark data processing
- SQL-based sales analysis
- Apache Airflow workflow orchestration
- Snowflake table creation
- Automated unit testing with GitHub Actions

## Project Structure

```text
retail-data-engineering-pipeline/
├── data/
│   └── raw_sales.csv
├── src/
│   ├── etl_pipeline.py
│   ├── data_validation.py
│   ├── pyspark_processing.py
│   └── snowflake_loader.py
├── sql/
│   └── sales_transformations.sql
├── dags/
│   └── retail_etl_dag.py
├── tests/
│   └── test_etl_pipeline.py
├── requirements.txt
└── README.md
```

## ETL Workflow
1. Extract retail sales data from CSV.
2. Clean and transform the data using Python.
3. Validate data quality.
4. Perform SQL transformations and sales analysis.
5. Process data using PySpark.
6. Orchestrate ETL tasks using Apache Airflow.
7. Prepare Snowflake table for data loading.
8. Run automated unit tests.

## Testing
Automated unit tests are configured using GitHub Actions.

## Project Objective
To demonstrate practical data engineering concepts, including ETL pipeline development, data processing, data validation, workflow orchestration, and database integration.
