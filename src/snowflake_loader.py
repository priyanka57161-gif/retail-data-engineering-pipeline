import os
import snowflake.connector

def load_to_snowflake():
    connection = snowflake.connector.connect(
        user=os.environ["SNOWFLAKE_USER"],
        password=os.environ["SNOWFLAKE_PASSWORD"],
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        warehouse=os.environ["SNOWFLAKE_WAREHOUSE"],
        database=os.environ["SNOWFLAKE_DATABASE"],
        schema=os.environ["SNOWFLAKE_SCHEMA"]
    )

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS RETAIL_SALES (
            ORDER_ID INT,
            CUSTOMER_ID VARCHAR(20),
            PRODUCT VARCHAR(100),
            QUANTITY INT,
            UNIT_PRICE FLOAT,
            ORDER_DATE DATE,
            TOTAL_SALES FLOAT
        )
    """)

    cursor.close()
    connection.close()
    print("Snowflake table created successfully.")

if __name__ == "__main__":
    load_to_snowflake()
