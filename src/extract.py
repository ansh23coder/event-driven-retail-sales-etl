import pandas as pd
from pathlib import Path


def extract_data(file_path):
    """
    Extract retail sales data from CSV.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Source file not found: {path}")

    df = pd.read_csv(path, dtype=str, keep_default_na=False)

    print(f"Extracted {len(df)} records from {path.name}")

    return df