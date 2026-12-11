import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Configuracao do projeto
BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "reports" / "charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

load_dotenv(BASE_DIR / ".env")

# Conexao com MySQL
url = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

# Configuracao visual
sns.set_theme(style="whitegrid")

# Consulta de vendas
query = """
SELECT
    o.order_id,
    o.order_purchase_timestamp,
    c.customer_state,
    COALESCE(
        p.product_category_name,
        'Nao informada'
    ) AS categoria,
    i.price AS faturamento
FROM order_items i
JOIN orders o ON i.order_id = o.order_id
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON i.product_id = p.product_id
WHERE o.order_status = 'delivered';
"""

try:
    with engine.connect() as connection:
        df = pd.read_sql(text(query), connection)
finally:
    engine.dispose()

# Tratamento dos dados
df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"]
)

df["mes"] = (
    df["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype(str)
)

print("Registros analisados:", len(df))
print(df.head())

# 01. Faturamento mensal
mensal = (
    df.groupby("mes")["faturamento"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(14, 6))

sns.lineplot(
    data=mensal,
    x="mes",
    y="faturamento",
    marker="o",
    color="#7B2FFF"
)

plt.title("Evolucao mensal do faturamento")
plt.xlabel("Mes")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "monthly_revenue.png",
    dpi=300
)

plt.close()

# 02. Top 10 categorias
categorias = (
    df.groupby("categoria")["faturamento"]
    .sum()
    .nlargest(10)
    .reset_index()
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=categorias,
    x="faturamento",
    y="categoria",
    color="#7B2FFF"
)

plt.title("Top 10 categorias por faturamento")
plt.xlabel("Faturamento (R$)")
plt.ylabel("Categoria")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_categories.png",
    dpi=300
)

plt.close()

# 03. Faturamento por estado
estados = (
    df.groupby("customer_state")["faturamento"]
    .sum()
    .nlargest(10)
    .reset_index()
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=estados,
    x="faturamento",
    y="customer_state",
    color="#7B2FFF"
)

plt.title("Top 10 estados por faturamento")
plt.xlabel("Faturamento (R$)")
plt.ylabel("Estado")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "revenue_by_state.png",
    dpi=300
)

plt.close()

print("\nAnalise exploratoria concluida!")
print("Graficos salvos em:", OUTPUT_DIR)
