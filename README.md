
# Retail Data Engineering Pipeline

## Project Overview
An end-to-end retail data engineering project using Python, SQL, PySpark, and Apache Airflow to process, clean, validate, and analyze retail sales data.

## Technologies Used
- Python
- Pandas
- SQL
- PySpark
- Apache Airflow
- Pytest
- Git and GitHub Actions

## Project Features
- CSV data ingestion
- Data cleaning and transformation
- Duplicate and missing-value removal
- Data quality validation
- Sales calculations
- PySpark data processing
- SQL-based sales analysis
- Airflow workflow orchestration
- Automated unit testing

## Project Structure

```text
retail-data-engineering-pipeline/
├── .github/
│   └── workflows/
├── dags/
│   └── retail_etl_dag.py
├── data/
│   └── raw_sales.csv
├── output/
├── sql/
│   └── sales_transformations.sql
├── src/
│   ├── etl_pipeline.py
│   ├── data_validation.py
│   ├── pyspark_processing.py
│   └── snowflake_loader.py
├── tests/
│   └── test_etl_pipeline.py
├── README.md
└── requirements.txt
```

## ETL Workflow

1. Extract retail sales data from CSV files.
2. Clean and transform data using Python and Pandas.
3. Validate data quality.
4. Calculate total sales.
5. Process sales data using PySpark.
6. Perform SQL-based sales analysis.
7. Orchestrate tasks using Apache Airflow.
8. Run automated tests using Pytest.

## SQL Analysis
- Product-wise sales analysis
- Daily revenue analysis
- Total quantity sold

## Testing
Unit tests are written using Pytest to verify duplicate removal and sales calculations.

## Project Objective
To demonstrate practical data engineering skills through data ingestion, ETL processing, data validation, distributed data processing, SQL analysis, workflow orchestration, and automated testing.
