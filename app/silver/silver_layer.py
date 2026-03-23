import pandas as pd
import os
from transform.transform_data import transform


def silver_layer(df: pd.DataFrame, table_name: str, columns: list) -> pd.DataFrame:
    print(f"[SILVER] Processing {table_name}")

    # 1. Selecionar colunas
    df = df[columns]

    # 2. Remover duplicados
    df = df.drop_duplicates()

    # Trandormações específicas para geolocation
    if table_name == "geolocation":
        df = transform(df)

    # 3. Converter datas automaticamente
    for col in df.columns:
        if "date" in col or "timestamp" in col:
            try:
                df[col] = pd.to_datetime(df[col])
            except:
                pass

    # 4. Reset index
    df = df.reset_index(drop=True)

    # 5. Criar diretório
    output_dir = f"silver/{table_name}"
    os.makedirs(output_dir, exist_ok=True)

    # 6. Salvar
    output_path = f"{output_dir}/data.csv"
    df.to_csv(output_path, index=False)

    print(f"[SILVER] Saved: {output_path}")

    return df