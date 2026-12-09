# Data Quality Report | Olist E-Commerce

## Objetivo
Avaliar a qualidade dos dados importados no MySQL antes da construção dos indicadores de Business Intelligence.

## Ambiente
- MySQL 8.0.46
- Banco: `bi_ecommerce`
- Fonte: Brazilian E-Commerce Public Dataset by Olist
- Script: `sql/02_data_quality.sql`
- Período observado: 04/09/2016 a 17/10/2018

## Resultados observados

| Verificação | Resultado | Avaliação |
|---|---:|---|
| Registros de clientes | 99.441 | Informativo |
| Clientes únicos | 96.096 | Informativo |
| Produtos sem categoria | 610 | Atenção |
| Pedidos sem itens | 775 | Investigar |
| Itens com preço ou frete negativo | 0 | Aprovado neste teste |
| Avaliações fora do intervalo de 1 a 5 | 0 | Aprovado neste teste |
| Pedidos entregues sem data de entrega | 8 | Atenção |

## Distribuição dos pedidos

| Status | Quantidade |
|---|---:|
| delivered | 96.478 |
| shipped | 1.107 |
| canceled | 625 |
| unavailable | 609 |
| invoiced | 314 |
| processing | 301 |
| created | 5 |
| approved | 2 |
| Total | 99.441 |

## Indicadores preliminares
- Pedidos entregues: 97,02% dos pedidos registrados.
- Pedidos cancelados: 0,63% dos pedidos registrados.
- Produtos sem categoria: 1,85% dos 32.951 produtos.
- Pedidos sem itens: 0,78% dos pedidos registrados.

## Regras analíticas propostas
1. Contar clientes distintos pelo `customer_unique_id`; a diferença de contagem não comprova duplicação indevida.
2. Representar categorias ausentes como `Não informada`, sem alterar os dados originais.
3. Investigar a distribuição dos pedidos sem itens por status antes de definir seu tratamento.
4. Excluir entregas sem data apenas de métricas que dependem dessa data; manter os pedidos nas demais contagens aplicáveis.
5. Separar pedidos cancelados de vendas concluídas. Definir explicitamente o escopo de cada KPI de receita.
6. Evitar multiplicação de valores ao combinar itens, pagamentos e avaliações, agregando cada tabela na granularidade adequada antes dos joins.

## Limitações e próximos passos
Os resultados foram obtidos nas consultas executadas no ambiente local e registrados a partir das capturas de tela. Os testes não representam uma auditoria completa. A causa dos pedidos sem itens ainda não foi determinada. Nenhum registro original foi excluído ou corrigido nesta etapa.

Próxima etapa: investigar pedidos sem itens por status e desenvolver consultas de desempenho comercial e KPIs.

## Investigação complementar — Pedidos sem itens

Dos 775 pedidos sem itens identificados na base:

- 603 estão indisponíveis;
- 164 estão cancelados;
- 5 estão criados;
- 2 estão faturados;
- 1 está enviado.

A análise demonstrou que 98,97% dos pedidos sem itens estão associados aos status de indisponibilidade e cancelamento.

Nenhum pedido com status de entregue apresentou ausência de itens.

**Decisão analítica:** preservar todos os registros originais, utilizar pedidos entregues nos indicadores de vendas concluídas e investigar separadamente os demais status.

A distribuição dos status indica uma associação, mas não comprova a causa da ausência dos itens.