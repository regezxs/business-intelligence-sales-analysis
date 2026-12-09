import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

# Carregar variáveis de ambiente
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

# Configurar conexão com MySQL
url = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

# Testar conexão
try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT DATABASE();")
        )

        print("Conexão realizada com sucesso!")
        print("Banco de dados:", result.scalar())

except Exception as erro:
    print("Erro na conexão:", erro)