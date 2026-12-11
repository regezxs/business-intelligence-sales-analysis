<div align="center">

# Business Intelligence | Sales Analytics

**Análise estratégica de vendas · E-commerce brasileiro · Olist**

![MySQL](https://img.shields.io/badge/MySQL-SQL-7952B3?style=for-the-badge&logo=mysql&logoColor=white)
![Python](https://img.shields.io/badge/Python-Pandas-7952B3?style=for-the-badge&logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-DAX-7952B3?style=for-the-badge&logo=powerbi&logoColor=white)
![Git](https://img.shields.io/badge/Git-Versionamento-7952B3?style=for-the-badge&logo=git&logoColor=white)

</div>

## Visão geral

Projeto de portfólio que demonstra um fluxo de Business Intelligence de ponta a ponta, da organização dos dados à interpretação de indicadores comerciais. O estudo utiliza dados históricos de um marketplace brasileiro para investigar vendas, categorias, distribuição regional, pagamentos e satisfação dos clientes.

## Dashboard interativo

![Visão geral do dashboard](images/dashboard_overview.png)

O painel reúne seis KPIs, evolução mensal do faturamento, ranking de categorias e distribuição por forma de pagamento. As segmentações permitem explorar estado, categoria, forma de pagamento e período (04/09/2016 a 17/10/2018).

<details>
<summary>Exemplo de análise segmentada — São Paulo e Beleza e Saúde</summary>

![Dashboard filtrado](images/dashboard_filtered.png)

</details>

## Indicadores de negócio

| Indicador | Resultado de referência |
|---|---:|
| Valor bruto dos produtos entregues | R$ 13.221.498,11 |
| Pedidos entregues | 96.478 |
| Ticket médio | R$ 137,04 |
| Itens vendidos | 110.197 |
| Taxa geral de cancelamento | 0,63% |
| Avaliação média | 4,09/5 |
| Participação do cartão de crédito por valor | 78,34% |

Os seis primeiros resultados são referências SQL informadas durante o projeto; o percentual de cartão de crédito foi observado no Power BI. O faturamento considera apenas o preço dos produtos de pedidos entregues, sem frete: não representa lucro, receita líquida ou receita própria da Olist.

## Principais insights

| Evidência | Implicação para o negócio |
|---|---|
| Beleza e Saúde lidera o faturamento, com R$ 1,23 milhão. | Investigar composição de vendas, preços e margem antes de ampliar investimentos. |
| São Paulo, Rio de Janeiro e Minas Gerais concentram cerca de 63,38% do faturamento. | Avaliar demanda regional, capacidade logística e oportunidades de expansão. |
| Novembro de 2017 apresentou crescimento de 52,37% frente a outubro. | Investigar sazonalidade e campanhas; Black Friday é uma hipótese, não causalidade comprovada. |
| Cartão de crédito representa 78,34% do valor dos pagamentos na visão geral. | Investigar condições de pagamento e comportamento de compra. |

Consulte o [relatório de análise comercial](reports/sales_analysis_report.md) para conhecer as evidências e limitações.

## Arquitetura da solução

```mermaid
flowchart LR
    A[CSV Olist] --> B[MySQL]
    B --> C[Python / Pandas]
    B --> D[Power BI]
    C -. análise exploratória .-> E[Relatórios e insights]
    D --> E
```

Diagrama conceitual das etapas analíticas, não uma especificação de integração automatizada.

### Modelo de dados

![Modelo relacional](images/data_model.png)

O modelo analítico possui sete tabelas e seis relacionamentos ativos, com pedidos, itens, pagamentos, avaliações, clientes, produtos e vendedores. As medidas DAX utilizam agregações, contexto de filtro e relacionamentos virtuais para análises específicas.

## Tecnologias e competências demonstradas

| Tecnologia | Aplicação |
|---|---|
| MySQL | Consultas, agregações, indicadores e validação de dados |
| Python / Pandas | Preparação e análise exploratória |
| Power BI Desktop | Modelagem relacional, visualizações e segmentações |
| DAX | Medidas, contexto de filtro, DISTINCTCOUNT, CALCULATE e TREATAS |
| Git / GitHub | Versionamento e documentação técnica |

## Estrutura do repositório

```text
business-intelligence-sales-analysis/
├── dashboard/              # Arquivos do painel
├── data/
│   ├── raw/                # CSVs originais (locais)
│   └── processed/          # Dados tratados (locais)
├── docs/
│   ├── data_dictionary.md
│   ├── data_model.md
│   └── dax_measures.md
├── images/
│   ├── dashboard_overview.png
│   ├── dashboard_filtered.png
│   └── data_model.png
├── powerbi/
│   └── README.md
├── python/
├── reports/
│   ├── data_quality_report.md
│   └── sales_analysis_report.md
├── sql/
├── .gitignore
└── README.md
```

## Documentação técnica

- [Dicionário de dados](docs/data_dictionary.md)
- [Modelagem de dados](docs/data_model.md)
- [Medidas DAX e regras de negócio](docs/dax_measures.md)
- [Qualidade dos dados](reports/data_quality_report.md)
- [Análise comercial](reports/sales_analysis_report.md)
- [Consultas SQL](sql/README.md)
- [Análise com Python](python/README.md)
- [Power BI](powerbi/README.md)

## Fonte de dados e reprodução

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), disponibilizado no Kaggle. Consulte os termos da fonte antes de redistribuir os dados, inclusive arquivos PBIX que possam incorporar registros originais.

1. Clone ou baixe o repositório.
2. Baixe a base Olist e extraia os CSVs em `data/raw/`.
3. Configure o MySQL e execute os scripts conforme as instruções em `sql/README.md`, começando por `sql/00_create_database.sql`.
4. Configure o ambiente Python e instale as dependências com `pip install -r python/requirements.txt`.
5. Siga as instruções em `python/README.md` para executar as análises.
6. Abra o arquivo PBIX, quando disponibilizado, no Power BI Desktop e ajuste as conexões locais conforme necessário.

Não versione credenciais, arquivos `.env` ou bases locais sem autorização. A reprodução completa depende da configuração das fontes e dos arquivos efetivamente publicados.

## Validação e limitações

- Foram realizados testes manuais de segmentação e revisão das nove medidas DAX e dos seis relacionamentos.
- A taxa geral de cancelamento de 0,63% foi restabelecida após ajuste da medida; sob filtro de categoria, pedidos sem itens identificáveis ficam fora do cálculo.
- O percentual de cartão de crédito foi conferido com medidas auxiliares no recorte SP + Beleza e Saúde (79,89%, com valores arredondados). Na visão geral, as medidas auxiliares utilizam um universo diferente de pedidos; a reconciliação permanece pendente.
- Pagamentos e avaliações são atributos do pedido, não necessariamente de cada produto. Pagamentos de pedidos com várias categorias não devem ser somados entre categorias como se fossem parcelas exclusivas.
- A propagação do filtro de forma de pagamento para todos os KPIs e a consistência das fatias da rosca com o percentual central ainda precisam de validação final.
- Os resultados SQL informados não foram reexecutados de forma independente. Não há evidência suficiente para atribuir crescimento a campanhas ou inferir lucratividade.

## Status e próximos passos

- [x] Estruturação e importação dos dados
- [x] Consultas e análise SQL
- [x] Construção do dashboard e modelagem Power BI
- [x] Revisão das medidas DAX e testes manuais
- [x] Documentação técnica e relatório comercial
- [ ] Reconciliação final dos pagamentos e revisão das interações
- [ ] Revisão de segurança, licença e tamanho dos arquivos antes da publicação
- [ ] Evolução: calendário contínuo, análise de atrasos e satisfação por experiência de entrega

## Autora

**Letícia Valentim Reges** — estudante de Análise e Desenvolvimento de Sistemas, com interesse em Análise de Dados, Business Intelligence e Análise de Sistemas.

[GitHub — regezxs](https://github.com/regezxs)

---

<div align="center">
Projeto de portfólio | SQL · Python · Power BI · DAX
</div>
