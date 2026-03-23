from config.tables_config import TABLES
from bronze.bronze_layer import bronze_layer
from silver.silver_layer import silver_layer
from gold.gold_layer import gold_order_metrics, gold_revenue_by_month


def run_pipeline():
    for table_name, config in TABLES.items():
        print(f"Processing {table_name}...")

        df_bronze = bronze_layer(
            config["source"]["file"],
            table_name
        )

        df_silver = silver_layer(
            df_bronze,
            table_name,
            config["silver"]["columns"]
        )

    gold_order_metrics()
    gold_revenue_by_month()


if __name__ == "__main__":
    run_pipeline()