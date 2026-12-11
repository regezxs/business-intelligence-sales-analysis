USE bi_ecommerce;

-- 01. Total de pedidos entregues
SELECT COUNT(*) AS pedidos_entregues
FROM orders
WHERE order_status = 'delivered';

-- 02. Valor total dos produtos vendidos
SELECT
    ROUND(SUM(i.price), 2) AS faturamento
FROM order_items i
INNER JOIN orders o
    ON i.order_id = o.order_id
WHERE o.order_status = 'delivered';

-- 03. Ticket medio por pedido
SELECT
    ROUND(
        SUM(i.price) / COUNT(DISTINCT o.order_id),
        2
    ) AS ticket_medio
FROM order_items i
INNER JOIN orders o
    ON i.order_id = o.order_id
WHERE o.order_status = 'delivered';

-- 04. Total de itens vendidos
SELECT COUNT(*) AS itens_vendidos
FROM order_items i
INNER JOIN orders o
    ON i.order_id = o.order_id
WHERE o.order_status = 'delivered';

-- 05. Taxa de cancelamento
SELECT
    ROUND(
        100.0 * SUM(order_status = 'canceled')
        / COUNT(*),
        2
    ) AS taxa_cancelamento
FROM orders;

-- 06. Avaliacao media
SELECT
    ROUND(AVG(review_score), 2) AS avaliacao_media
FROM order_reviews;

SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS mes,
    COUNT(DISTINCT o.order_id) AS total_pedidos,
    ROUND(SUM(i.price), 2) AS faturamento
FROM orders o
INNER JOIN order_items i
    ON o.order_id = i.order_id
WHERE o.order_status = 'delivered'
GROUP BY mes
ORDER BY mes;

SELECT
    COALESCE(p.product_category_name, 'Nao informada') AS categoria,
    COUNT(*) AS itens_vendidos,
    ROUND(SUM(i.price), 2) AS faturamento
FROM order_items i
INNER JOIN products p
    ON i.product_id = p.product_id
INNER JOIN orders o
    ON i.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY categoria
ORDER BY faturamento DESC
LIMIT 10;
SELECT
    c.customer_state AS estado,
    COUNT(DISTINCT o.order_id) AS total_pedidos,
    ROUND(SUM(i.price), 2) AS faturamento
FROM customers c
INNER JOIN orders o
    ON c.customer_id = o.customer_id
INNER JOIN order_items i
    ON o.order_id = i.order_id
WHERE o.order_status = 'delivered'
GROUP BY estado
ORDER BY faturamento DESC;
WITH vendas_mensais AS (
    SELECT
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS mes,
        SUM(i.price) AS faturamento
    FROM orders o
    INNER JOIN order_items i
        ON o.order_id = i.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY mes
),
comparativo AS (
    SELECT
        mes,
        faturamento,
        LAG(faturamento) OVER (
            ORDER BY mes
        ) AS faturamento_anterior
    FROM vendas_mensais
)
SELECT
    mes,
    ROUND(faturamento, 2) AS faturamento,
    ROUND(faturamento_anterior, 2) AS mes_anterior,
    ROUND(
        100 * (faturamento - faturamento_anterior)
        / NULLIF(faturamento_anterior, 0),
        2
    ) AS crescimento_percentual
FROM comparativo
ORDER BY mes;
