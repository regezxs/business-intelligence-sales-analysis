# Documentação técnica — Medidas DAX

**Projeto:** E-commerce | Sales Analytics  
**Ferramenta:** Microsoft Power BI  
**Linguagem:** Data Analysis Expressions (DAX)

## 1. Objetivo

Documentar as nove medidas do modelo analítico, suas regras de negócio, dependências e comportamento no contexto de filtros.

## 2. Catálogo de medidas

| Medida | Tabela de origem | Finalidade |
|---|---|---|
| Faturamento | fact_order_items | Receita de produtos de pedidos entregues |
| Pedidos Entregues | dim_customers | Contagem distinta de pedidos entregues com itens |
| Ticket Medio | dim_customers | Receita por pedido entregue |
| Itens Vendidos | dim_customers | Contagem de linhas de itens entregues |
| Taxa Cancelamento | dim_customers | Proporção de pedidos cancelados |
| Avaliacao Media | dim_customers | Média das notas de avaliação |
| Percentual Cartao Credito | dim_customers | Participação do cartão de crédito no valor pago |
| Total Pagamentos Filtrados | fact_payments | Valor pago associado aos pedidos com itens no contexto |
| Total Cartao Credito | fact_payments | Valor pago com cartão de crédito no contexto |

## 3. Fórmulas e regras de negócio

### 3.1. Faturamento

```dax
Faturamento =
CALCULATE(
    SUM(fact_order_items[price]),
    fact_orders[order_status] = "delivered"
)
```

Soma o preço dos produtos de pedidos entregues. Não inclui frete. Depende da propagação do filtro de pedidos para itens.

### 3.2. Pedidos Entregues

```dax
Pedidos Entregues =
CALCULATE(
    DISTINCTCOUNT(fact_order_items[order_id]),
    fact_orders[order_status] = "delivered"
)
```

Conta pedidos distintos com itens entregues, evitando contar várias vezes pedidos com múltiplos itens e respeitando o contexto de categoria.

### 3.3. Ticket Medio

```dax
Ticket Medio =
DIVIDE([Faturamento], [Pedidos Entregues], 0)
```

Divide a receita de produtos pelo número de pedidos entregues. Retorna zero quando o denominador é zero ou vazio. Sob filtro de categoria, representa a receita da categoria por pedido que contém seus itens, não necessariamente o valor integral do pedido.

### 3.4. Itens Vendidos

```dax
Itens Vendidos =
CALCULATE(
    COUNTROWS(fact_order_items),
    fact_orders[order_status] = "delivered"
)
```

Conta linhas de itens de pedidos entregues, assumindo que cada linha representa um item vendido.

### 3.5. Taxa Cancelamento

```dax
Taxa Cancelamento =
VAR PedidosCategoria =
    VALUES(fact_order_items[order_id])

VAR TaxaGeral =
    DIVIDE(
        CALCULATE(
            COUNTROWS(fact_orders),
            fact_orders[order_status] = "canceled"
        ),
        COUNTROWS(fact_orders),
        0
    )

VAR TaxaCategoria =
    DIVIDE(
        CALCULATE(
            COUNTROWS(fact_orders),
            fact_orders[order_status] = "canceled",
            TREATAS(PedidosCategoria, fact_orders[order_id])
        ),
        CALCULATE(
            COUNTROWS(fact_orders),
            TREATAS(PedidosCategoria, fact_orders[order_id])
        ),
        0
    )

RETURN
    IF(
        ISCROSSFILTERED(dim_products),
        TaxaCategoria,
        TaxaGeral
    )
```

Calcula a proporção de pedidos cancelados sobre o total de pedidos. Quando produtos estão filtrados, utiliza `TREATAS` para transferir os identificadores dos pedidos com itens da categoria para a tabela de pedidos. Cancelamentos sem itens associados não entram no cálculo por categoria.

### 3.6. Avaliacao Media

```dax
Avaliacao Media =
VAR PedidosCategoria =
    VALUES(fact_order_items[order_id])
RETURN
    IF(
        ISCROSSFILTERED(dim_products),
        CALCULATE(
            AVERAGE(fact_reviews[review_score]),
            TREATAS(PedidosCategoria, fact_orders[order_id])
        ),
        AVERAGE(fact_reviews[review_score])
    )
```

Calcula a média das notas registradas. Sob filtro de produtos, considera avaliações dos pedidos que contêm os itens selecionados. Trata-se de uma média por registro de avaliação, não de uma nota individual de produto.

### 3.7. Percentual Cartao Credito

```dax
Percentual Cartao Credito =
VAR PedidosCategoria =
    VALUES(fact_order_items[order_id])

RETURN
    CALCULATE(
        DIVIDE(
            CALCULATE(
                SUM(fact_payments[payment_value]),
                REMOVEFILTERS(fact_payments[Forma de Pagamento]),
                fact_payments[payment_type] = "credit_card"
            ),
            CALCULATE(
                SUM(fact_payments[payment_value]),
                REMOVEFILTERS(fact_payments[Forma de Pagamento]),
                REMOVEFILTERS(fact_payments[payment_type])
            ),
            0
        ),
        FILTER(
            VALUES(fact_orders[order_id]),
            NOT ISCROSSFILTERED(dim_products)
                || fact_orders[order_id] IN PedidosCategoria
        )
    )
```

Calcula a participação monetária do cartão de crédito no total de pagamentos, removendo os filtros de forma de pagamento indicados na fórmula. Sob filtro de produtos, restringe os pagamentos aos pedidos que contêm os itens selecionados. Não representa a porcentagem de transações nem uma alocação proporcional de pagamentos por produto.

### 3.8. Total Pagamentos Filtrados

```dax
Total Pagamentos Filtrados =
CALCULATE(
    SUM(fact_payments[payment_value]),
    TREATAS(
        VALUES(fact_order_items[order_id]),
        fact_payments[order_id]
    )
)
```

Medida auxiliar para conferência dos valores pagos pelos pedidos com itens no contexto de filtros. Pode excluir pedidos sem itens mesmo sem filtro de categoria.

### 3.9. Total Cartao Credito

```dax
Total Cartao Credito =
CALCULATE(
    [Total Pagamentos Filtrados],
    fact_payments[payment_type] = "credit_card"
)
```

Medida auxiliar para conferência dos pagamentos por cartão de crédito. Mantém os demais filtros aplicáveis, inclusive eventual filtro sobre a coluna traduzida de forma de pagamento.

## 4. Validação funcional

Resultados exibidos no dashboard durante os testes manuais:

| Indicador | Visão geral | SP + Beleza e Saúde |
|---|---:|---:|
| Faturamento | R$ 13,22 milhões | R$ 453,92 mil |
| Pedidos Entregues | 96 mil | 4 mil |
| Ticket Medio | R$ 137,04 | R$ 122,18 |
| Itens Vendidos | 110 mil | 4 mil |
| Taxa Cancelamento | 0,47% | 0,58% |
| Avaliacao Media | 4,09 | 4,28 |
| Percentual Cartao Credito | 78,34% | 79,89% |

Na visão filtrada, os cartões auxiliares apresentaram R$ 418,57 mil em cartão de crédito e R$ 523,96 mil em pagamentos. A divisão dos valores arredondados resulta em aproximadamente 79,89%, consistente com o indicador exibido.

Na visão geral, os cartões auxiliares exibiram R$ 12,44 milhões e R$ 15,85 milhões, cuja razão aproximada é 78,49%, diferente dos 78,34% do indicador principal. As medidas auxiliares restringem o universo a pedidos com itens; essa é uma possível explicação para a diferença, que deve ser confirmada com valores não arredondados e filtros equivalentes.

## 5. Formatação recomendada

| Indicador | Formato sugerido |
|---|---|
| Faturamento e valores de pagamento | Moeda (BRL) |
| Ticket Medio | Moeda (BRL), duas casas decimais |
| Pedidos Entregues e Itens Vendidos | Número inteiro |
| Taxa Cancelamento e Percentual Cartao Credito | Porcentagem, duas casas decimais |
| Avaliacao Media | Número decimal, duas casas decimais |

A exportação das medidas não apresentou valores na coluna de formato. A tabela acima registra recomendações coerentes com os visuais, não metadados confirmados do modelo.

## 6. Considerações sobre o modelo

- Os relacionamentos entre pedidos, itens, pagamentos e avaliações utilizam `order_id`.
- Os relacionamentos de produtos e vendedores com itens utilizam `product_id` e `seller_id`.
- O uso de `TREATAS` permite aplicar filtros de pedidos em outras tabelas sem exigir alterações globais na direção dos relacionamentos.
- Com relacionamentos unidirecionais de pedidos para pagamentos, o filtro de forma de pagamento não necessariamente afeta os indicadores de receita e pedidos. Essa interação deve ser testada separadamente.
- Pagamentos e avaliações são registrados no nível de pedido; seus valores podem abranger várias categorias e não devem ser somados entre categorias como se fossem exclusivos.

## 7. Escopo da documentação

As nove fórmulas foram preservadas conforme a exportação fornecida. Os resultados são registros dos testes manuais exibidos no relatório, não uma auditoria independente da base de dados ou do arquivo PBIX.
