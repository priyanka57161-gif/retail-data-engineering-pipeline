import pandas as pd
import os

INPUT_FILE = "data/raw_sales.csv"
OUTPUT_FILE = "output/cleaned_sales.csv"


def extract_data():
    return pd.read_csv(INPUT_FILE)


def transform_data(df):
    df = df.drop_duplicates()

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )
    df["unit_price"] = pd.to_numeric(
        df["unit_price"], errors="coerce"
    )

    df = df.dropna()

    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ]

    df["total_sales"] = df["quantity"] * df["unit_price"]

    return df


def load_data(df):
    os.makedirs("output", exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)


def run_pipeline():
    data = extract_data()
    cleaned_data = transform_data(data)
    load_data(cleaned_data)

    print("ETL pipeline completed successfully!")
    print(cleaned_data.head())


if __name__ == "__main__":
    run_pipeline()
    
