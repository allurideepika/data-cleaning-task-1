
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. SET UP PROJECT PATHS
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "netflix_titles.csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 2. LOAD THE ORIGINAL DATASET
# --------------------------------------------------
df = pd.read_csv(INPUT_FILE)

print("=" * 55)
print("       NETFLIX DATA CLEANING PROJECT")
print("=" * 55)

rows_before = len(df)
columns_before = len(df.columns)
missing_before = int(df.isnull().sum().sum())
duplicates_before = int(df.duplicated().sum())

print("\nBEFORE CLEANING")
print("Rows:", rows_before)
print("Columns:", columns_before)
print("Missing values:", missing_before)
print("Duplicate rows:", duplicates_before)

# Save the original data quality report
quality_before = pd.DataFrame({
    "column": df.columns,
    "data_type": df.dtypes.astype(str).values,
    "missing_count": df.isnull().sum().values,
    "missing_percentage": (
        df.isnull().mean().values * 100
    ).round(2)
})

quality_before.to_csv(
    OUTPUT_DIR / "quality_before.csv",
    index=False
)

# --------------------------------------------------
# 3. STANDARDIZE COLUMN NAMES
# --------------------------------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# --------------------------------------------------
# 4. CLEAN TEXT VALUES
# --------------------------------------------------
text_columns = df.select_dtypes(
    include=["object", "string"]
).columns

for column in text_columns:
    df[column] = df[column].map(
        lambda value: value.strip()
        if isinstance(value, str)
        else value
    )

# Treat empty strings as missing values
df = df.replace(r"^\s*$", pd.NA, regex=True)

# --------------------------------------------------
# 5. REMOVE EXACT DUPLICATE ROWS
# --------------------------------------------------
duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates().copy()

# --------------------------------------------------
# 6. HANDLE MISSING VALUES
# --------------------------------------------------
# Use "Unknown" for missing categorical information.
# Keep missing dates and numeric values as missing
# rather than inventing information.

categorical_columns = [
    "type",
    "director",
    "cast",
    "country",
    "rating",
    "listed_in",
    "description"
]

for column in categorical_columns:
    if column in df.columns:
        df[column] = df[column].fillna("Unknown")

# --------------------------------------------------
# 7. STANDARDIZE DATE FORMAT
# --------------------------------------------------
if "date_added" in df.columns:
    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

    df["date_added"] = df["date_added"].dt.strftime(
        "%Y-%m-%d"
    )

# --------------------------------------------------
# 8. SAVE CLEANED DATASET
# --------------------------------------------------
CLEANED_FILE = OUTPUT_DIR / "netflix_titles_cleaned.csv"

df.to_csv(CLEANED_FILE, index=False)

# --------------------------------------------------
# 9. GENERATE AFTER-CLEANING QUALITY REPORT
# --------------------------------------------------
quality_after = pd.DataFrame({
    "column": df.columns,
    "data_type": df.dtypes.astype(str).values,
    "missing_count": df.isnull().sum().values,
    "missing_percentage": (
        df.isnull().mean().values * 100
    ).round(2)
})

quality_after.to_csv(
    OUTPUT_DIR / "quality_after.csv",
    index=False
)

# --------------------------------------------------
# 10. VALIDATE AND SUMMARIZE RESULTS
# --------------------------------------------------
rows_after = len(df)
missing_after = int(df.isnull().sum().sum())
duplicates_after = int(df.duplicated().sum())

summary = f"""
NETFLIX DATA CLEANING SUMMARY
=============================

BEFORE CLEANING
Rows: {rows_before}
Columns: {columns_before}
Missing values: {missing_before}
Duplicate rows: {duplicates_before}

AFTER CLEANING
Rows: {rows_after}
Columns: {len(df.columns)}
Missing values: {missing_after}
Duplicate rows: {duplicates_after}

CLEANING ACTIONS
- Standardized column names.
- Removed leading and trailing whitespace.
- Converted blank text fields into missing values.
- Removed exact duplicate records.
- Replaced missing categorical values with Unknown.
- Standardized date_added to YYYY-MM-DD.
- Preserved missing dates and numeric values.

OUTPUT
netflix_titles_cleaned.csv
quality_before.csv
quality_after.csv

VALIDATION
Column names unique: {df.columns.is_unique}
Duplicate rows remaining: {duplicates_after}
"""

(OUTPUT_DIR / "cleaning_summary.txt").write_text(
    summary, encoding="utf-8"
)

print("\n" + summary)
print("Cleaned dataset saved successfully!")
print("Output folder:", OUTPUT_DIR)
