import os
import pandas as pd

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

# Configuração do ambiente
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "raw"

load_dotenv(BASE_DIR / ".env")

# Conexão com MySQL
url = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

# Ordem de importação
tabelas = {
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "product_category_name_translation":
        "product_category_name_translation.csv",
    "geolocation": "olist_geolocation_dataset.csv"
}


def importar_tabela(tabela, arquivo):

    print(f"\nProcessando: {tabela}")

    caminho = DATA_DIR / arquivo

    df = pd.read_csv(
        caminho,
        dtype=str,
        keep_default_na=False
    )

    total_esperado = len(df)

    # Tratamento de dados
    for coluna in df.columns:

        if coluna.endswith("zip_code_prefix"):
            df[coluna] = df[coluna].str.zfill(5)

        elif (
            coluna.endswith("_date")
            or coluna.endswith("_timestamp")
            or coluna == "order_approved_at"
        ):
            df[coluna] = pd.to_datetime(
                df[coluna].replace("", None),
                errors="raise"
            )

    # Converter campos vazios em NULL
    df = df.astype(object)
    df = df.where(pd.notna(df), None)
    df = df.replace("", None)

    with engine.begin() as connection:

        total_atual = connection.execute(
            text(f"SELECT COUNT(*) FROM `{tabela}`")
        ).scalar()

        # Preservar tabelas já importadas
        if total_atual == total_esperado:
            print(f"[OK] {tabela} já importada.")
            return

        if total_atual > 0:
            raise ValueError(
                f"Tabela {tabela} parcialmente preenchida."
            )

        # Importação em lotes
        df.to_sql(
            name=tabela,
            con=connection,
            if_exists="append",
            index=False,
            chunksize=1000,
            method="multi"
        )

        # Validação
        total_final = connection.execute(
            text(f"SELECT COUNT(*) FROM `{tabela}`")
        ).scalar()

        if total_final != total_esperado:
            raise ValueError(
                f"Divergência na tabela {tabela}."
            )

    print(f"[OK] {tabela}: {total_final} registros")


# Executar pipeline
if __name__ == "__main__":

    print("=" * 50)
    print("PIPELINE ETL - BUSINESS INTELLIGENCE")
    print("=" * 50)

    try:
        for tabela, arquivo in tabelas.items():
            importar_tabela(tabela, arquivo)

        print("\n" + "=" * 50)
        print("ETL CONCLUIDO COM SUCESSO!")
        print("=" * 50)

    except Exception as erro:
        print(f"\n[ERRO] {erro}")
        raise SystemExit(1)

    finally:
        engine.dispose()