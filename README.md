# Data Quality Checker

A Python project that checks basic data quality issues in CSV files before analysis or loading into a database.

## Current Features

- Loads a CSV file from the project data folder
- Reports dataset shape
- Shows a data preview
- Displays column data types
- Counts missing values
- Counts duplicate rows
- Creates a deduplicated DataFrame

## Project Structure

```text
data-quality-checker/
├── data/
│   └── sample_customers.csv
├── src/
│   └── data_quality_check.py
└── README.md
```

## Technologies

- Python 3
- pandas
- pathlib
- GitHub
- GitHub Desktop