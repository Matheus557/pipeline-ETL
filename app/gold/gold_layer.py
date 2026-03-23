import pandas as pd
import os


def gold_order_metrics():
    print("[GOLD] Processing order metrics")

    orders = pd.read_csv("silver/orders/data.csv")
    items = pd.read_csv("silver/order_items/data.csv")
    payments = pd.read_csv("silver/order_payments/data.csv")

    # join
    df = items.merge(payments, on="order_id", how="left")

    # agregação
    df_gold = df.groupby("order_id").agg({
        "price": "sum",
        "freight_value": "sum",
        "payment_value": "sum"
    }).reset_index()

    # métricas
    df_gold["total_order_value"] = df_gold["price"] + df_gold["freight_value"]

    # salvar
    os.makedirs("gold", exist_ok=True)
    df_gold.to_parquet("gold/order_metrics.parquet", index=False)

    print("[GOLD] Saved: gold/order_metrics.parquet")

    return df_gold

def gold_revenue_by_month():
    print("[GOLD] Processing revenue by month")

    orders = pd.read_csv("silver/orders/data.csv")
    items = pd.read_csv("silver/order_items/data.csv")

    # garantir datetime
    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"]
    )

    # join
    df = orders.merge(items, on="order_id", how="left")

    # criar coluna de mês
    df["year_month"] = df["order_purchase_timestamp"].dt.to_period("M")

    # agregação
    df_gold = df.groupby("year_month").agg({
        "price": "sum",
        "freight_value": "sum"
    }).reset_index()

    df_gold["revenue"] = df_gold["price"] + df_gold["freight_value"]

    # salvar
    df_gold.to_parquet("gold/revenue_by_month.parquet", index=False)

    print("[GOLD] Saved: gold/revenue_by_month.parquet")

    return df_gold