import os
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

# Localizar a raiz do projeto
BASE_DIR = Path(__file__).resolve().parents[1]

# Carregar credenciais
load_dotenv(BASE_DIR / ".env")

# Conectar ao MySQL
url = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

# Localizar arquivo CSV
arquivo = BASE_DIR / "data" / "raw" / "olist_customers_dataset.csv"

try:
    # Extração
    df = pd.read_csv(
        arquivo,
        dtype={"customer_zip_code_prefix": str}
    )

    print(f"Registros encontrados: {len(df)}")

    # Transformação
    df["customer_zip_code_prefix"] = (
        df["customer_zip_code_prefix"].str.zfill(5)
    )

    # Carregamento
    with engine.begin() as connection:

        total = connection.execute(
            text("SELECT COUNT(*) FROM customers")
        ).scalar()

        if total > 0:
            raise ValueError("A tabela já contém registros.")

        df.to_sql(
            name="customers",
            con=connection,
            if_exists="append",
            index=False,
            chunksize=1000,
            method="multi"
        )

        total = connection.execute(
            text("SELECT COUNT(*) FROM customers")
        ).scalar()

        if total != len(df):
            raise ValueError("Quantidade de registros divergente.")

    print("Importação concluída com sucesso!")
    print(f"Total de registros no MySQL: {total}")

except Exception as erro:
    print(f"Erro na importação: {erro}")

finally:
    engine.dispose()