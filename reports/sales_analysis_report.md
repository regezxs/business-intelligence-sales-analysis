# Sales Analysis Report — Olist

## 1. Resumo executivo

Este projeto analisa o desempenho histórico de um marketplace brasileiro de e-commerce, utilizando MySQL, Python e Power BI para apoiar a interpretação de indicadores comerciais, operacionais e de satisfação dos clientes.

Os resultados apresentados indicam concentração regional das vendas, predominância do cartão de crédito por valor financeiro e oportunidades de investigação sobre sazonalidade e desempenho das categorias.

## 2. Escopo e metodologia

- **MySQL:** consultas analíticas, agregações e indicadores comerciais.
- **Python:** análise exploratória dos dados, conforme o fluxo do projeto.
- **Power BI:** modelagem relacional, medidas DAX, visualização e segmentação interativa.
- **Período disponível no filtro do dashboard:** 04/09/2016 a 17/10/2018.

O faturamento corresponde à soma do preço dos produtos de pedidos entregues, sem frete. Não representa lucro, receita líquida ou receita própria da Olist.

## 3. Indicadores de desempenho

| Indicador | Resultado SQL informado | Dashboard (exibição arredondada) |
|---|---:|---:|
| Valor bruto dos produtos entregues | R$ 13.221.498,11 | R$ 13,22 milhões |
| Pedidos entregues | 96.478 | 96 mil |
| Ticket médio | R$ 137,04 | R$ 137,04 |
| Itens vendidos | 110.197 | 110 mil |
| Taxa de cancelamento | 0,63% | 0,47% |
| Avaliação média | 4,09/5 | 4,09/5 |
| Participação do cartão de crédito por valor | Não informado | 78,34% |

A taxa de cancelamento SQL foi informada para todos os pedidos. A medida DAX utiliza todos os pedidos no contexto geral e restringe os pedidos aos itens da categoria quando há filtro de produtos. A diferença observada entre SQL e Power BI permanece pendente de reconciliação: sem filtros de produtos e com populações equivalentes, os resultados deveriam coincidir. Devem ser verificados os filtros ativos, o período, a população importada e os numeradores e denominadores de ambas as consultas.

## 4. Desempenho por categoria

| Categoria | Valor bruto dos produtos entregues |
|---|---:|
| Beleza e Saúde | R$ 1.233.131,72 |
| Relógios e Presentes | R$ 1.166.176,98 |
| Cama, Mesa e Banho | R$ 1.023.434,76 |

Beleza e Saúde lidera o faturamento. Entre as dez categorias de maior faturamento, Cama, Mesa e Banho possui o maior volume de itens (10.953).

**Insight:** liderança em volume não implica liderança em faturamento. Recomenda-se investigar preço médio por item, composição das vendas e margem de contribuição antes de decidir sobre investimentos comerciais.

## 5. Desempenho regional

| Estado | Valor bruto dos produtos entregues |
|---|---:|
| São Paulo | R$ 5.067.633,16 |
| Rio de Janeiro | R$ 1.759.651,13 |
| Minas Gerais | R$ 1.552.481,83 |

São Paulo registra 40.501 pedidos entregues. Os três estados concentram aproximadamente 63,38% do valor bruto analisado.

**Insight:** a concentração regional sugere priorizar investigações sobre demanda, capacidade logística e oportunidades de expansão. Os dados não demonstram, isoladamente, a rentabilidade dessas regiões.

## 6. Evolução temporal

Novembro de 2017 registra R$ 987.765,37, com crescimento de 52,37% em relação a outubro, conforme os resultados SQL informados. A Black Friday constitui uma hipótese explicativa, não uma causa comprovada.

O dashboard apresenta a evolução mensal do faturamento ao longo do período visualizado. Os resultados SQL mensais anteriormente fornecidos terminam em março de 2018; por isso, não é possível afirmar qual foi o melhor mês de toda a base a partir desses resultados.

**Recomendação:** comparar meses equivalentes, utilizar calendário mensal contínuo e investigar campanhas, sazonalidade e disponibilidade de produtos.

## 7. Formas de pagamento

O dashboard apresenta cartão de crédito, boleto bancário, vale-compra, cartão de débito e pagamentos não definidos.

O indicador geral de cartão de crédito exibe 78,34% do valor financeiro. Essa proporção não representa necessariamente a porcentagem de clientes ou de pedidos que utilizam cartão.

No teste com São Paulo e Beleza e Saúde, os cartões auxiliares exibiram R$ 418,57 mil em cartão de crédito e R$ 523,96 mil em pagamentos filtrados, compatíveis, por arredondamento, com o indicador de 79,89%.

Na visão geral, os cartões auxiliares exibiram R$ 12,44 milhões e R$ 15,85 milhões, cuja razão aproximada é 78,49%. As medidas auxiliares restringem o universo aos pedidos presentes na tabela de itens, enquanto a medida principal não impõe essa restrição na ausência de filtro de produtos. Essa diferença de escopo é uma explicação possível, ainda não reconciliada de forma independente.

Pagamentos associados a uma categoria representam valores dos pedidos que contêm itens dessa categoria, não necessariamente valores exclusivos dos produtos selecionados. Pedidos com múltiplas categorias podem aparecer em mais de um recorte.

**Recomendação:** investigar parcelamento, custos de processamento e alternativas de pagamento antes de propor mudanças na estratégia comercial.

## 8. Satisfação dos clientes

A avaliação média geral apresentada é 4,09 em uma escala de 1 a 5. No recorte de São Paulo e Beleza e Saúde, o dashboard apresentou 4,28.

A diferença é descritiva e não comprova superioridade estatística. A avaliação está associada ao pedido, não necessariamente a um produto individual.

**Recomendação:** analisar distribuição das notas, quantidade de avaliações, atrasos e comentários para identificar oportunidades de melhoria.

## 9. Dashboard e validação

O dashboard reúne seis indicadores principais, evolução mensal do faturamento, ranking das dez categorias por faturamento e distribuição por forma de pagamento.

Os filtros disponíveis são Estado, Categoria, Forma de Pagamento e Período.

Foram realizados testes manuais de segmentação e conferência de medidas durante o desenvolvimento. O recorte de São Paulo e Beleza e Saúde apresentou faturamento de R$ 453,92 mil, ticket médio de R$ 122,18, taxa de cancelamento de 0,58% e avaliação média de 4,28.

A existência de um filtro não garante sua propagação a todos os indicadores. Em particular, o relacionamento unidirecional de pedidos para pagamentos não propaga automaticamente filtros de pagamento para pedidos e itens. A medida percentual de cartão também remove explicitamente filtros de forma de pagamento. Essas interações devem ser consideradas na interpretação.

Documentação complementar:

- [Dicionário de dados](../docs/data_dictionary.md)
- [Medidas DAX](../docs/dax_measures.md)
- [Modelo de dados](../docs/data_model.md)
- [Consultas SQL](../sql/03_sales_analysis.sql)
- [Dashboard Power BI](../dashboard/business_intelligence_sales.pbix)

## 10. Limitações e próximos passos

- Novembro de 2016 não aparece na série SQL de pedidos entregues. LAG compara a linha anterior disponível, não necessariamente o mês calendário anterior.
- Volumes iniciais reduzidos podem distorcer percentuais de crescimento.
- Não há informações suficientes sobre custos e margens para medir lucratividade.
- A análise é histórica e não deve ser interpretada como retrato atual do mercado.
- Os resultados SQL e Power BI foram fornecidos pela autora; não houve execução independente das consultas nem auditoria da base.
- A análise exploratória em Python integra o projeto, mas seus resultados específicos não foram disponibilizados nesta revisão.
- Recomenda-se reconciliar as taxas de cancelamento e os universos de pagamento, validar todas as interações dos filtros e construir uma dimensão calendário contínua.

## 11. Conclusão

A solução integra análise SQL, exploração de dados e visualização interativa para transformar registros de e-commerce em indicadores úteis à tomada de decisão. Os resultados permitem identificar concentração comercial, padrões de pagamento e oportunidades de investigação, respeitando as limitações dos dados e dos critérios de cálculo.

**Autora:** Letícia Valentim Reges
