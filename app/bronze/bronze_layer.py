import pandas as pd
from datetime import datetime
import os


def bronze_layer(file_path: str, table_name: str) -> pd.DataFrame:
    # 1. Extract (raw)
    df = pd.read_csv(file_path)

    # 2. Metadata (IMPORTANTE em projetos reais)
    ingestion_date = datetime.now().strftime("%Y-%m-%d")
    df["ingestion_date"] = ingestion_date

    # 3. Criar diretório particionado
    output_dir = f"bronze/{table_name}/{ingestion_date}"
    os.makedirs(output_dir, exist_ok=True)

    # 4. Salvar arquivo
    output_path = f"{output_dir}/data.csv"
    df.to_csv(output_path, index=False)

    print(f"[BRONZE] Saved: {output_path}")

    return df