"""
data_cleaning.py

Purpose:
Load and clean a messy sales dataset by standardizing column names,
removing whitespace, handling missing values, and filtering invalid numbers.
This script outputs a cleaned CSV file for further analysis.
"""

import pandas as pd

# Function: load_data
def load_data(file_path: str):
    """Load CSV data from the given file path."""
    df = pd.read_csv(file_path)
    return df


# Function: clean_column_names
def clean_column_names(df):
    """Standardize column names: lowercase, replace spaces with underscores."""
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    return df


# Function: handle_missing_values
def handle_missing_values(df):
    """Handle missing numeric values."""
    df = df.dropna()
    return df


# Function: remove_invalid_rows
def remove_invalid_rows(df):
    """Remove rows with negative values."""
    df = df[df["price"] >= 0]
    df = df[df["quantity"] >= 0]
    return df
