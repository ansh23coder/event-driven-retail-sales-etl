
# Event-Driven Retail Sales ETL

A Python-based ETL pipeline that extracts, validates, transforms, and processes retail sales data using Pandas.

## Features
- Extract retail sales data from CSV.
- Validate records and identify invalid data.
- Transform and clean sales data.
- Store processed data in Parquet format.
- Separate rejected records for data quality checks.

## Tech Stack
- Python 3.13
- Pandas
- PyArrow
- Pytest

## Project Structure
```text
event-driven-retail-sales-etl/
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
├── src/
│   ├── pipeline.py
│   └── validate.py
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

```bash
git clone https://github.com/ansh23coder/event-driven-retail-sales-etl.git

cd event-driven-retail-sales-etl

python -m venv .venv
```

Activate environment (Windows):

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Pipeline

```bash
python -m src.pipeline
```

## Run Tests

```bash
pytest
```

## Output

- Processed sales data: `data/processed/`
- Rejected records: `data/rejected/`

## Author

**Anupam**  
GitHub: [@ansh23coder](https://github.com/ansh23coder)
