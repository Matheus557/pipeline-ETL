import pandas as pd


def extract() -> pd.DataFrame:
    """
    Extract step of the ETL pipeline.

    Responsibilities:
    - Read raw dataset
    - Return dataframe for transformation
    """

    print("Starting extract step...")

    file_path = "app/data/olist_geolocation_dataset.csv"

    try:
        df = pd.read_csv(file_path)

        print("File successfully loaded.")
        print(f"Rows extracted: {len(df)}")
        print(f"Columns: {list(df.columns)}")

        return df

    except Exception as e:
        print("Error during extraction:", e)
        raise