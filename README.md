
# Netflix Dataset — Data Cleaning and Preprocessing

## Project Overview
This project demonstrates data cleaning and preprocessing using Python and Pandas on the Netflix Movies and TV Shows dataset.

The objective is to improve data consistency, handle missing values appropriately, remove exact duplicate records, and prepare a structured dataset for further analysis.

## Tools and Technologies
- Python
- Pandas
- VS Code
- Git and GitHub

## Dataset
The dataset contains Netflix movie and TV show information, including titles, directors, cast, country, release year, rating, duration, genres/categories, and descriptions.

## Data Cleaning Steps
1. Inspected the original dataset.
2. Standardized column names.
3. Removed leading and trailing whitespace from text values.
4. Treated blank strings as missing values.
5. Removed exact duplicate rows.
6. Replaced missing categorical information with `Unknown`.
7. Standardized the date-added format to `YYYY-MM-DD`.
8. Exported the cleaned dataset.
9. Generated before-and-after data quality reports.
10. Validated the cleaned output.

## Project Structure

```text
Data-Cleaning-Task1/
├── data/
│   └── netflix_titles.csv
├── output/
│   ├── netflix_titles_cleaned.csv
│   ├── quality_before.csv
│   ├── quality_after.csv
│   └── cleaning_summary.txt
├── inspect_data.py
├── clean_data.py
└── README.md
```

## How to Run

Install Pandas:

```bash
python -m pip install pandas
```

Inspect the original dataset:

```bash
python inspect_data.py
```

Run the cleaning process:

```bash
python clean_data.py
```

## Outputs
- `netflix_titles_cleaned.csv`: cleaned dataset.
- `quality_before.csv`: data quality before cleaning.
- `quality_after.csv`: data quality after cleaning.
- `cleaning_summary.txt`: summary of cleaning results.

## Validation
The cleaned dataset was checked for duplicate rows, duplicate column names, missing values, and successful file loading.

Missing values may remain in fields where replacing them would introduce unsupported information.

## Conclusion
This project demonstrates a reproducible data cleaning workflow and documents the changes made to the original dataset. The resulting data is better structured for subsequent exploratory data analysis.

## Author
Deepika Alluri
