# Modelagem de Dados | E-Commerce Sales Analytics

## 1. Objetivo

Documentar o modelo semântico utilizado no Power BI para analisar desempenho comercial, pedidos, produtos, pagamentos e satisfação dos clientes.

## 2. Arquitetura

O modelo relacional analítico possui sete tabelas e seis relacionamentos ativos. A tabela `fact_orders` conecta pedidos aos itens, pagamentos, avaliações e clientes. Produtos e vendedores conectam-se aos itens. A arquitetura contém múltiplas tabelas fato e não corresponde a um esquema estrela puro.

```mermaid
erDiagram
    dim_customers ||--|| fact_orders : customer_id
    fact_orders ||--o{ fact_order_items : order_id
    fact_orders ||--o{ fact_payments : order_id
    fact_orders ||--o{ fact_reviews : order_id
    dim_products ||--o{ fact_order_items : product_id
    dim_sellers ||--o{ fact_order_items : seller_id
```

## 3. Catálogo de tabelas

| Tabela | Tipo | Granularidade esperada | Identificador |
|---|---|---|---|
| dim_customers | Dimensão | Registro de cliente associado ao pedido | customer_id |
| dim_products | Dimensão | Produto | product_id |
| dim_sellers | Dimensão | Vendedor | seller_id |
| fact_orders | Fato | Pedido | order_id |
| fact_order_items | Fato | Item do pedido | order_id + order_item_id |
| fact_payments | Fato | Registro de pagamento do pedido | order_id + payment_sequential |
| fact_reviews | Fato | Registro de avaliação | review_id (unicidade a verificar) |

A granularidade e os identificadores compostos são descrições esperadas da estrutura; a unicidade deve ser confirmada por consultas aos dados. `customer_unique_id` permite identificar clientes recorrentes, diferentemente de `customer_id`.

## 4. Relacionamentos

| Origem do filtro | Destino | Coluna | Cardinalidade | Direção |
|---|---|---|---|---|
| dim_customers | fact_orders | customer_id | 1:1 | Ambos |
| fact_orders | fact_order_items | order_id | 1:N | Única |
| fact_orders | fact_payments | order_id | 1:N | Única |
| fact_orders | fact_reviews | order_id | 1:N | Única |
| dim_products | fact_order_items | product_id | 1:N | Única |
| dim_sellers | fact_order_items | seller_id | 1:N | Única |

Configurações registradas conforme as telas de edição dos relacionamentos apresentadas no Power BI. Todos estavam ativos nessas telas.

## 5. Propagação de filtros

- Estado: `dim_customers[customer_state]`, com propagação por pedidos.
- Categoria: dimensão `dim_products`, com propagação direta para os itens. A coluna `Categoria` contém nomes de apresentação; `product_category_name` contém os nomes originais.
- Forma de pagamento: `fact_payments[Forma de Pagamento]`, derivada do tipo de pagamento.
- Período: `fact_orders[order_purchase_timestamp]`, correspondente à data de compra.

Filtros de categoria e pagamento não se propagam automaticamente em sentido inverso pelas relações unidirecionais. Medidas específicas utilizam `TREATAS`, conjuntos de pedidos e condições de contexto para tratar parte dessas necessidades. A interação de cada filtro com cada indicador deve ser validada separadamente.

## 6. Regras analíticas

- Faturamento: soma do preço dos itens de pedidos entregues, sem incluir frete.
- Pedidos entregues: contagem distinta de pedidos entregues presentes nos itens.
- Itens vendidos: contagem de registros de itens de pedidos entregues.
- Ticket médio: faturamento dividido pelos pedidos entregues.
- Cancelamento: proporção de pedidos cancelados no universo definido pela medida.
- Avaliação média: média das notas dos registros de avaliação no contexto da medida.
- Participação do cartão de crédito: proporção monetária dos pagamentos em cartão de crédito, removendo filtros de tipo e forma de pagamento conforme a medida.

Consulte [Medidas DAX](dax_measures.md) para as expressões completas.

## 7. Validação e limitações

Foram realizados testes manuais com filtros de estado e categoria. No cenário São Paulo / Beleza e Saúde, os cartões auxiliares exibiram R$ 418,57 mil em cartão de crédito e R$ 523,96 mil em pagamentos, compatíveis com aproximadamente 79,89%.

Na visão geral, os cartões auxiliares e o indicador principal apresentaram pequena divergência. Os universos de pedidos das medidas não são necessariamente idênticos; a causa exata requer conferência dos registros.

A análise por categoria de pagamentos e avaliações ocorre no nível do pedido, não no nível do item. Um pedido com várias categorias pode contribuir para mais de uma categoria; os valores não devem ser interpretados como pagamentos exclusivamente atribuídos a cada produto.

Pedidos sem itens podem ficar fora de medidas que utilizam conjuntos de IDs de `fact_order_items`. Isso merece atenção especial no cálculo de cancelamento. Não foi realizada auditoria independente dos arquivos de dados ou do PBIX nesta documentação.

## 8. Melhorias futuras

- Criar dimensão calendário dedicada para análises temporais.
- Centralizar medidas em uma tabela de medidas.
- Validar unicidade das chaves e integridade referencial com SQL.
- Documentar uma matriz de interações entre filtros e indicadores.
- Definir critérios de atribuição de pagamentos por categoria, caso seja necessário obter valores aditivos por produto.

## 9. Documentação relacionada

- [Dicionário de dados](data_dictionary.md)
- [Medidas DAX](dax_measures.md)
