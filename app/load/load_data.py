import time
import pandas as pd
from sqlalchemy import create_engine


def load(df: pd.DataFrame) -> None:
    """
    Load step of the ETL pipeline.

    Responsibilities:
    - Connect to PostgreSQL
    - Load transformed data into database
    """

    print("Starting load step...")

    # Espera o banco iniciar (Docker)
    print("Waiting for database to start...")
    time.sleep(2)

    try:
        engine = create_engine(
            "postgresql://admin:admin@postgres:5432/etl_db"
        )

        print("Database connection established.")

        df.to_sql(
            name="geolocation",
            con=engine,
            if_exists="replace",  # replace / append
            index=False
        )

        print(f"{len(df)} rows successfully loaded into PostgreSQL.")

    except Exception as e:
        print("Error while loading data:", e)

    print("Load step finished.")