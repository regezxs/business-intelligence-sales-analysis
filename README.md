# Business Intelligence | Análise Estratégica de Vendas

Projeto de portfólio para demonstrar um fluxo de Business Intelligence de ponta a ponta: organização dos dados, consultas SQL, análise exploratória com Python e construção de dashboards no Power BI.

## Objetivo

Analisar dados públicos de e-commerce brasileiro para identificar padrões de vendas, comportamento de pedidos, desempenho de produtos e oportunidades de melhoria para o negócio.

## Tecnologias

- **MySQL** — armazenamento, consultas e transformação dos dados.
- **Python (VS Code)** — preparação e análise exploratória com Pandas.
- **Power BI Desktop** — modelagem analítica, indicadores e dashboards.
- **Git/GitHub** — versionamento e documentação.

## Fonte de dados

Será utilizado o [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), disponibilizado publicamente no Kaggle.

> Os dados são públicos e anonimizados. Consulte os termos e as condições de uso da fonte antes de redistribuir os arquivos originais. Este repositório não inclui a base de dados.

## Estrutura do projeto

```text
business-intelligence-sales-analysis/
├── data/
│   ├── raw/                 # Arquivos originais (não versionar)
│   └── processed/           # Dados tratados (não versionar)
├── docs/
│   └── data_dictionary.md
├── powerbi/
│   └── README.md
├── python/
│   ├── README.md
│   └── requirements.txt
├── reports/
│   └── .gitkeep
├── sql/
│   ├── 00_create_database.sql
│   └── README.md
├── .gitignore
└── README.md
```

## Perguntas de negócio

1. Como o faturamento e o volume de pedidos evoluem ao longo do tempo?
2. Quais categorias concentram maior volume de vendas?
3. Quais estados e regiões apresentam maior participação?
4. Qual é o ticket médio dos pedidos?
5. Como os atrasos e cancelamentos se distribuem?
6. Qual é a relação entre avaliação dos clientes e experiência de entrega?

## Indicadores planejados

- Receita de vendas (com definição documentada)
- Quantidade de pedidos
- Ticket médio
- Quantidade de itens vendidos
- Participação por categoria e região
- Percentual de pedidos cancelados
- Prazo e situação de entrega
- Nota média das avaliações

## Etapas

- [x] Definir objetivo, ferramentas e estrutura inicial.
- [ ] Baixar e inventariar os arquivos da base Olist.
- [ ] Criar o banco e importar as tabelas no MySQL.
- [ ] Explorar e validar os dados com SQL.
- [ ] Realizar limpeza e análise exploratória com Python.
- [ ] Construir o modelo e os dashboards no Power BI.
- [ ] Registrar insights e recomendações.

## Como começar

1. Clone ou baixe este repositório.
2. Baixe a base Olist pelo link da fonte de dados.
3. Extraia os CSVs em `data/raw/` (essa pasta não será enviada ao Git).
4. Abra o MySQL Workbench e execute `sql/00_create_database.sql`.
5. Siga as instruções de importação que serão adicionadas nas próximas etapas.

## Status

**Etapa 1 — Planejamento e estrutura inicial concluídos.**

Este projeto está em desenvolvimento. Resultados, métricas e conclusões serão publicados após a importação e validação dos dados.
