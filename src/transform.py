import pandas as pd


def transform_data(df):

    df = df.copy()

    # Calculate total sales
    df["total_sales"] = (
        df["quantity"] * df["unit_price"]
    )

    # Standardize date format
    df["order_date"] = df["order_date"].dt.strftime(
        "%Y-%m-%d"
    )

    # Create sales aggregation
    sales_summary = (
        df.groupby(["region", "category"], as_index=False)
        .agg(
            total_orders=("order_id", "nunique"),
            total_quantity=("quantity", "sum"),
            total_revenue=("total_sales", "sum")
        )
    )

    return df, sales_summary