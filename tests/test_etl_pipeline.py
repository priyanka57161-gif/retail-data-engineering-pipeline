import pandas as pd
from src.etl_pipeline import transform_data


def test_remove_duplicates():
    df = pd.DataFrame({
        "order_id": [101, 101],
        "customer_id": ["C001", "C001"],
        "product": ["Laptop", "Laptop"],
        "quantity": [2, 2],
        "unit_price": [45000, 45000],
        "order_date": ["2026-01-05", "2026-01-05"]
    })

    result = transform_data(df)
    assert len(result) == 1


def test_calculate_total_sales():
    df = pd.DataFrame({
        "order_id": [101],
        "customer_id": ["C001"],
        "product": ["Laptop"],
        "quantity": [2],
        "unit_price": [45000],
        "order_date": ["2026-01-05"]
    })

    result = transform_data(df)
    assert result["total_sales"].iloc[0] == 90000
