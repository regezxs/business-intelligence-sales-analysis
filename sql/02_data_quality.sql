USE bi_ecommerce;

-- 01. Verificar clientes distintos
SELECT
    COUNT(*) AS total_registros,
    COUNT(DISTINCT customer_unique_id) AS clientes_unicos
FROM customers;

-- 02. Verificar produtos sem categoria
SELECT COUNT(*) AS produtos_sem_categoria
FROM products
WHERE product_category_name IS NULL;

-- 03. Verificar status dos pedidos
SELECT
    order_status,
    COUNT(*) AS quantidade
FROM orders
GROUP BY order_status
ORDER BY quantidade DESC;

-- 04. Verificar periodo da base
SELECT
    MIN(order_purchase_timestamp) AS primeira_venda,
    MAX(order_purchase_timestamp) AS ultima_venda
FROM orders;

-- 05. Verificar pedidos sem itens
SELECT COUNT(*) AS pedidos_sem_itens
FROM orders o
LEFT JOIN order_items i
    ON o.order_id = i.order_id
WHERE i.order_id IS NULL;

-- 06. Verificar valores negativos
SELECT COUNT(*) AS valores_invalidos
FROM order_items
WHERE price < 0 OR freight_value < 0;

-- 07. Verificar avaliacoes invalidas
SELECT COUNT(*) AS avaliacoes_invalidas
FROM order_reviews
WHERE review_score NOT BETWEEN 1 AND 5;

-- 08. Verificar pedidos entregues sem data de entrega
SELECT COUNT(*) AS entregas_sem_data
FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NULL;