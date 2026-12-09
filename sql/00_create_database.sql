-- Projeto: Business Intelligence | Análise Estratégica de Vendas
-- Etapa 1: criação do banco de dados no MySQL.
-- Execute este script no MySQL Workbench.

CREATE DATABASE IF NOT EXISTS bi_ecommerce
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE bi_ecommerce;

-- As tabelas serão criadas após a conferência dos CSVs da base Olist.
-- Isso evita definir tipos, chaves e relacionamentos sem validar
-- a estrutura real dos arquivos de origem.
