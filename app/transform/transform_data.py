from unidecode import unidecode
import pandas as pd


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Data transformation step.

    Responsibilities:
    - Standardize text fields
    - Handle missing values
    - Enforce correct data types
    - Remove duplicates
    """

    print("Starting data transformation...")

    # -----------------------------
    # Data Standardization
    # -----------------------------
    df['geolocation_city'] = (
        df['geolocation_city']
        .fillna("unknown")
        .astype(str)
        .str.strip()
        .apply(unidecode)
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    df['geolocation_state'] = (
        df['geolocation_state']
        .fillna("unknown")
        .astype(str)
        .str.strip()
        .str.upper()
    )

    # -----------------------------
    # Handle Missing Values
    # -----------------------------
    df['geolocation_zip_code_prefix'] = df['geolocation_zip_code_prefix'].fillna(0)
    df['geolocation_lat'] = df['geolocation_lat'].fillna(0)
    df['geolocation_lng'] = df['geolocation_lng'].fillna(0)
    df['geolocation_city'] = df['geolocation_city'].fillna("Unknown")
    df['geolocation_state'] = df['geolocation_state'].fillna("Unknown")

    # -----------------------------
    # Enforce Data Types
    # -----------------------------
    df['geolocation_zip_code_prefix'] = df['geolocation_zip_code_prefix'].astype(int)
    df['geolocation_lat'] = df['geolocation_lat'].astype(float)
    df['geolocation_lng'] = df['geolocation_lng'].astype(float)

    # -----------------------------
    # Remove Duplicates
    # -----------------------------
    df = df.drop_duplicates()

    # -----------------------------
    # Data Quality Check
    # -----------------------------
    print("Rows after transformation:", len(df))
    print("Null values per column:")
    print(df.isnull().sum())

    print("Transformation completed.")

    return df