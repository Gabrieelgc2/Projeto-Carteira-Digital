-- ============================================================================
-- MINI-SPRINT 1: INFRAESTRUTURA
-- Script de criação da base de dados de homologação e usuário da API
-- ============================================================================

-- Criar base de dados de homologação
CREATE DATABASE IF NOT EXISTS wallet_homolog
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Usar a base de dados
USE wallet_homolog;

-- Criar usuário da API com permissões limitadas
-- Primeiro, remover o usuário se já existir
DROP USER IF EXISTS 'api_wallet'@'localhost';

-- Criar novo usuário
CREATE USER 'api_wallet'@'localhost' IDENTIFIED BY 'api_wallet_secure_pwd';

-- Conceder apenas permissões necessárias (SELECT, INSERT, UPDATE, DELETE)
GRANT SELECT, INSERT, UPDATE, DELETE ON wallet_homolog.* TO 'api_wallet'@'localhost';

-- Aplicar as permissões
FLUSH PRIVILEGES;

-- ============================================================================
-- Confirmação
-- ============================================================================
SELECT 'Base de dados wallet_homolog criada com sucesso!' AS status;
SELECT 'Usuário api_wallet criado com sucesso!' AS status;
