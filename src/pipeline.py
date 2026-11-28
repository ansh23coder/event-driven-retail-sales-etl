from pathlib import Path

from src.extract import extract_data
from src.validate import validate_data
from src.transform import transform_data


BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "retail_sales.csv"

PROCESSED_DIR = BASE_DIR / "output" / "processed"
REJECTED_DIR = BASE_DIR / "output" / "rejected"
SUMMARY_DIR = BASE_DIR / "output" / "summary"


def run_pipeline():

    print("\n========== ETL PIPELINE STARTED ==========\n")

    # Step 1: Extract
    raw_df = extract_data(INPUT_FILE)

    # Step 2: Validate
    valid_df, rejected_df = validate_data(raw_df)

    # Step 3: Transform
    transformed_df, sales_summary = transform_data(valid_df)

    # Step 4: Create output directories
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REJECTED_DIR.mkdir(parents=True, exist_ok=True)
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True)

    # Step 5: Save processed data as Parquet
    transformed_df.to_parquet(
        PROCESSED_DIR / "retail_sales.parquet",
        engine="pyarrow",
        index=False
    )

    # Step 6: Save rejected records
    rejected_df.to_csv(
        REJECTED_DIR / "rejected_records.csv",
        index=False
    )

    # Step 7: Save aggregation
    sales_summary.to_csv(
        SUMMARY_DIR / "sales_summary.csv",
        index=False
    )

    sales_summary.to_parquet(
        SUMMARY_DIR / "sales_summary.parquet",
        engine="pyarrow",
        index=False
    )

    print("\n========== ETL PIPELINE COMPLETED ==========")

    print(f"Processed records: {len(transformed_df)}")
    print(f"Rejected records: {len(rejected_df)}")

    print("\nOutput files generated successfully!")


if __name__ == "__main__":
    run_pipeline()