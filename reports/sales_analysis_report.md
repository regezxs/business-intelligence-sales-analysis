# Sales Analysis Report --- Olist

## Escopo

Análise histórica de e-commerce com MySQL. O faturamento representa o
valor bruto dos produtos de pedidos entregues, sem frete, e não
representa lucro ou receita líquida da Olist.

## Indicadores

  Indicador                                           Resultado
  ----------------------------------------- -------------------
  Valor bruto dos produtos                    R\$ 13.221.498,11
  Pedidos entregues                                      96.478
  Ticket médio                                       R\$ 137,04
  Itens vendidos                                        110.197
  Taxa de cancelamento (todos os pedidos)                 0,63%
  Avaliação média (todas as avaliações)                  4,09/5

## Categorias

Beleza e saúde lidera o faturamento (R\$ 1.233.131,72), seguida por
relógios e presentes (R\$ 1.166.176,98) e cama, mesa e banho (R\$
1.023.434,76). Entre as dez categorias de maior faturamento, cama, mesa
e banho possui o maior volume de itens (10.953).

## Desempenho regional

São Paulo lidera com R\$ 5.067.633,16 e 40.501 pedidos entregues. Rio de
Janeiro registra R\$ 1.759.651,13 e Minas Gerais R\$ 1.552.481,83. Os
três estados concentram aproximadamente 63,38% do valor bruto analisado.

## Evolução temporal

Novembro de 2017 registra R\$ 987.765,37, com crescimento de 52,37% em
relação a outubro. A Black Friday é uma hipótese a investigar, não uma
causa comprovada.

## Limitações e próximos passos

-   Os resultados mensais fornecidos terminam em março de 2018; não
    permitem determinar o melhor mês de toda a base.
-   Novembro de 2016 não aparece na série de pedidos entregues. LAG
    compara a linha anterior disponível, não necessariamente o mês
    calendário anterior.
-   Volumes iniciais reduzidos distorcem percentuais de crescimento.
-   A análise utiliza resultados SQL apresentados pela autora; não houve
    execução independente das consultas.
-   Próximos passos: calendário mensal completo, análise exploratória em
    Python e dashboard Power BI.
