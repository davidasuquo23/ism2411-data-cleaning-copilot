"""
data_cleaning.py

Purpose:
Load and clean a messy sales dataset by standardizing column names,
removing whitespace, handling missing values, and filtering invalid numbers.
This script outputs a cleaned CSV file for further analysis.
"""

import pandas as pd

# ------------------------------------------------------------
# Function: load_data
# Purpose: Load the raw sales CSV into a DataFrame.
# ------------------------------------------------------------
def load_data(file_path: str):
    """
    Load CSV data. Raises a clear error message if the file cannot be found.
    """
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {file_path}")


# ------------------------------------------------------------
# Function: clean_column_names
# Purpose: Standardize column names for clarity and consistency.
# ------------------------------------------------------------
def clean_column_names(df):
    """
    Convert column names to lowercase and convert spaces or hyphens to underscores.
    This ensures consistent naming for analysis.
    """
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )
    return df


# ------------------------------------------------------------
# Function: handle_missing_values
# Purpose: Handle missing prices and quantities consistently.
# ------------------------------------------------------------
def handle_missing_values(df):
    """
    Drop rows with missing price or quantity because these values are essential
    for sales analysis. Filling them could distort totals.
    """
    df = df.dropna(subset=["price", "quantity"])
    return df


# ------------------------------------------------------------
# Function: remove_invalid_rows
# Purpose: Remove rows with negative numbers (invalid sales data).
# ------------------------------------------------------------
def remove_invalid_rows(df):
    """
    Remove rows where price or quantity are negative.
    Negative values are entry errors and should not be included.
    """
    df = df[df["price"] >= 0]
    df = df[df["quantity"] >= 0]
    return df

# ------------------------------------------------------------
# Main cleaning pipeline
# ------------------------------------------------------------
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())

