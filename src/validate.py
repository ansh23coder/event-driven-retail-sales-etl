import pandas as pd


def validate_data(df):

    df = df.copy()

    # Remove unnecessary spaces
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Identify duplicate orders (keep first occurrence)
    duplicate_mask = df["order_id"].duplicated(keep="first")

    # Convert columns to appropriate data types
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )

    df["unit_price"] = pd.to_numeric(
        df["unit_price"], errors="coerce"
    )

    rejection_reasons = []

    for index, row in df.iterrows():

        reasons = []

        if duplicate_mask.loc[index]:
            reasons.append("Duplicate order ID")

        if not row["order_id"]:
            reasons.append("Missing order ID")

        if not row["customer_id"]:
            reasons.append("Missing customer ID")

        if not row["product_name"]:
            reasons.append("Missing product name")

        if pd.isna(row["order_date"]):
            reasons.append("Invalid order date")

        if pd.isna(row["quantity"]) or row["quantity"] <= 0:
            reasons.append("Invalid quantity")

        elif row["quantity"] % 1 != 0:
            reasons.append("Quantity must be a whole number")

        if pd.isna(row["unit_price"]) or row["unit_price"] < 0:
            reasons.append("Invalid unit price")

        rejection_reasons.append("; ".join(reasons))

    df["rejection_reason"] = rejection_reasons

    valid_df = df[df["rejection_reason"] == ""].copy()
    rejected_df = df[df["rejection_reason"] != ""].copy()

    valid_df["quantity"] = valid_df["quantity"].astype(int)

    print(f"Valid records: {len(valid_df)}")
    print(f"Rejected records: {len(rejected_df)}")

    return valid_df, rejected_df