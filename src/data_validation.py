
import pandas as pd


def validate_data(file_path):
    df = pd.read_csv(file_path)

    checks = {
        "Missing Values": df.isnull().sum().sum(),
        "Duplicate Records": df.duplicated().sum(),
        "Invalid Quantity": (df["quantity"] <= 0).sum(),
        "Invalid Price": (df["unit_price"] <= 0).sum()
    }

    for check, result in checks.items():
        print(f"{check}: {result}")

    if all(value == 0 for value in checks.values()):
        print("Data Validation Passed")
    else:
        print("Data Validation Failed")


if __name__ == "__main__":
    validate_data("output/cleaned_sales.csv")
    
