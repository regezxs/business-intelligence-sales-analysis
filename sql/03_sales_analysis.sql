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