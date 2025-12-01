# 🪙 Projeto Carteira Digital

Uma **API RESTful de Carteira Digital** moderna e escalável, desenvolvida com as melhores práticas de engenharia de software.

![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green?style=flat-square&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange?style=flat-square&logo=mysql)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 🎯 Sobre o Projeto

Este projeto é um **template de referência** para implementar uma **API de Carteira Digital** na disciplina **Projeto Banco de Dados**. 

A carteira digital permite gerenciar múltiplas criptomoedas e moedas fiduciárias com segurança, validação de transações e integração com APIs externas de cotação.

### 🚀 Tecnologias

| Tecnologia | Versão | Propósito |
|-----------|--------|----------|
| **FastAPI** | 0.104+ | Framework web assíncrono |
| **Python** | 3.10+ | Linguagem |
| **MySQL** | 8.0+ | Banco de dados relacional |
| **SQLAlchemy** | 2.0+ | ORM/Query builder |
| **Coinbase API** | v2 | Cotação de moedas em tempo real |
| **Pydantic** | 2.0+ | Validação de dados |

---

## ✨ Funcionalidades

### 💳 Carteira
- ✅ Criar carteira com chave pública e privada
- ✅ Listar todas as carteiras (admin)
- ✅ Visualizar informações da carteira
- ✅ Bloquear carteira (desativar)

### 💰 Saldos
- ✅ Consultar saldo total
- ✅ Consultar saldo por moeda (BTC, ETH, SOL, USD, BRL)
- ✅ Histórico de movimentações

### 📥 Depósitos
- ✅ Realizar depósito (sem taxa)
- ✅ Validação automática de moeda
- ✅ Atualização instantânea de saldo

### 📤 Saques
- ✅ Realizar saque com validação de chave privada
- ✅ Taxa automática de 1%
- ✅ Registro completo de transação

### 🔄 Conversão de Moedas
- ✅ Converter entre moedas usando cotação real
- ✅ Integração com API Coinbase (grátis)
- ✅ Taxa de conversão de 2%
- ✅ Suporte a múltiplos pares de moedas

### 🔁 Transferências
- ✅ Transferir entre carteiras
- ✅ Validação de saldo e chave privada
- ✅ Taxa de transferência 0.5%
- ✅ Auditoria completa

---

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter instalado:

```bash
✅ Python 3.10+     → https://www.python.org/downloads/
✅ MySQL 8.0+       → https://www.mysql.com/downloads/
✅ Git (opcional)   → https://git-scm.com/
```

### Verificar versões:
```bash
python --version
mysql --version
```

---

## 🚀 Instalação Rápida

### 1️⃣ Clonar o Repositório

```bash
git clone https://github.com/seu-usuario/carteira-digital.git
cd carteira-digital
```

### 2️⃣ Criar Ambiente Virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\Activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Configurar Banco de Dados

**Abra o MySQL:**
```bash
mysql -u root -p
```

**Execute o script SQL:**
```sql
SOURCE sql/DDL_Carteira_Digital.sql;
```

Isso irá criar:
- 📦 Banco de dados `wallet_homolog`
- 👤 Usuário restrito `wallet_api_homolog`
- 📊 Todas as tabelas necessárias

### 5️⃣ Criar arquivo `.env`

Crie o arquivo `.env` na raiz do projeto:

```env
# 🗄️ Banco de Dados
DB_HOST=localhost
DB_PORT=3306
DB_USER=wallet_api_homolog
DB_PASSWORD=api123
DB_NAME=wallet_homolog

# 💰 Taxas
TAXA_SAQUE_PERCENTUAL=0.01
TAXA_CONVERSAO_PERCENTUAL=0.02
TAXA_TRANSFERENCIA_PERCENTUAL=0.005

# 🔐 Segurança
PRIVATE_KEY_SIZE=32
PUBLIC_KEY_SIZE=20
```

### 6️⃣ Executar a API

```bash
uvicorn main:app --reload
```

Acesse a documentação interativa:

👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

---

## 📁 Estrutura do Projeto

```
carteira-digital/
│
├── 📂 api/
│   ├── 📂 models/
│   │   └── carteira_models.py          (Modelos Pydantic)
│   │
│   ├── 📂 routers/                     ⭐ NOVOS
│   │   ├── __init__.py
│   │   ├── carteira_router.py          (Gerenciar carteiras)
│   │   ├── deposito_router.py          (Depósitos)
│   │   ├── saque_router.py             (Saques)
│   │   ├── conversao_router.py         (Conversão moedas)
│   │   └── transferencia_router.py     (Transferências)
│   │
│   ├── 📂 services/                    ⭐ NOVOS
│   │   ├── __init__.py
│   │   ├── carteira_service_novo.py    (Lógica carteiras)
│   │   ├── deposito_saque_service.py   (Lógica dep/saq)
│   │   ├── conversao_service.py        (Lógica conversão)
│   │   └── transferencia_service.py    (Lógica transferência)
│   │
│   ├── 📂 persistence/
│   │   ├── 📂 repositories/
│   │   │   ├── carteira_repository_novo.py
│   │   │   ├── moeda_repository_v2.py
│   │   │   └── transacoes_repository_novo.py
│   │   └── db.py                       (Conexão MySQL)
│   │
│   └── main.py                         (Aplicação FastAPI)
│
├── 📂 sql/
│   └── DDL_Carteira_Digital.sql        (Schema do banco)
│
├── requirements.txt
├── .env                                (Variáveis de ambiente)
└── README.md
```

---

## 🔌 API Endpoints

### 🔑 Autenticação (Chave Privada)

Operações sensíveis (saque, transferência, conversão) requerem **chave privada** no request body.

### Carteiras

| Método | Endpoint | Descrição | Status |
|--------|----------|-----------|--------|
| `POST` | `/carteiras` | Criar nova carteira | 201 |
| `GET` | `/carteiras` | Listar todas (admin) | 200 |
| `GET` | `/carteiras/{endereco}` | Obter informações | 200 |
| `GET` | `/carteiras/{endereco}/saldos` | Ver saldos | 200 |
| `DELETE` | `/carteiras/{endereco}` | Bloquear carteira | 200 |

### Depósitos

| Método | Endpoint | Descrição | Taxa |
|--------|----------|-----------|------|
| `POST` | `/carteiras/{endereco}/depositos` | Depositar | 0% |

### Saques

| Método | Endpoint | Descrição | Taxa |
|--------|----------|-----------|------|
| `POST` | `/carteiras/{endereco}/saques` | Sacar | 1% |

### Conversões

| Método | Endpoint | Descrição | Taxa |
|--------|----------|-----------|------|
| `POST` | `/carteiras/{endereco}/conversoes` | Converter moeda | 2% |

### Transferências

| Método | Endpoint | Descrição | Taxa |
|--------|----------|-----------|------|
| `POST` | `/carteiras/{endereco}/transferencias` | Transferir | 0.5% |



# 🗄️ Script de Criação do Banco de Dados

## 📋 Instruções

1. Abra o **MySQL Workbench**
2. Crie uma nova conexão ou use uma existente
3. Copie e cole todo o script abaixo
4. Execute (`Ctrl + Enter`)

---

## 🚀 Script Completo

### ⚠️ IMPORTANTE

> Este script criará um novo banco de dados. Se já existe um banco anterior, ele será **DELETADO**.

---

````sql
-- ============================================================================
-- 🪙 PROJETO CARTEIRA DIGITAL - SCRIPT DE CRIAÇÃO
-- ============================================================================
-- Data: 2025-12-01
-- Versão: 1.0
-- ============================================================================

-- ============================================================================
-- 1️⃣ CONFIGURAÇÃO INICIAL - LIMPEZA E SEGURANÇA
-- ============================================================================

-- Remover banco anterior (se existir)
DROP DATABASE IF EXISTS wallet_homolog;
DROP USER IF EXISTS 'wallet_api_homolog'@'%';

-- Confirmação de execução
SELECT '✅ Banco de dados anterior removido' AS status;

-- ============================================================================
-- 2️⃣ CRIAÇÃO DO BANCO DE DADOS
-- ============================================================================

CREATE DATABASE IF NOT EXISTS wallet_homolog 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

SELECT '✅ Banco de dados "wallet_homolog" criado com sucesso!' AS status;

-- ============================================================================
-- 3️⃣ CRIAÇÃO DO USUÁRIO RESTRITO
-- ============================================================================

-- ⚠️ ATENÇÃO: Em produção, use uma senha mais segura!
CREATE USER IF NOT EXISTS 'wallet_api_homolog'@'%' IDENTIFIED BY 'api123';

SELECT '✅ Usuário "wallet_api_homolog" criado com sucesso!' AS status;

-- ============================================================================
-- 4️⃣ CONCESSÃO DE PRIVILÉGIOS
-- ============================================================================

-- Conceder apenas permissões DML (SELECT, INSERT, UPDATE, DELETE)
GRANT SELECT, INSERT, UPDATE, DELETE ON wallet_homolog.* TO 'wallet_api_homolog'@'%';

-- Aplicar as mudanças de privilégios imediatamente
FLUSH PRIVILEGES;

SELECT '✅ Privilégios concedidos ao usuário!' AS status;

-- ============================================================================
-- 5️⃣ SELECIONAR O BANCO DE DADOS
-- ============================================================================

USE wallet_homolog;

SELECT '✅ Usando banco de dados: wallet_homolog' AS status;

-- ============================================================================
-- MINI-SPRINT 2: CARTEIRA, MOEDAS E SALDOS
-- ============================================================================

-- ============================================================================
-- 📍 TABELA 1: MOEDA
-- ============================================================================

CREATE TABLE IF NOT EXISTS MOEDA (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID único da moeda',
    sigla VARCHAR(10) NOT NULL UNIQUE COMMENT 'Sigla: BTC, ETH, SOL, USD, BRL',
    nome VARCHAR(50) NOT NULL COMMENT 'Nome completo: Bitcoin, Ethereum, etc',
    tipo ENUM('CRYPTO', 'FIAT') NOT NULL DEFAULT 'FIAT' COMMENT 'Tipo: criptomoeda ou moeda fiduciária',
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Data de criação',
    
    INDEX idx_sigla (sigla),
    INDEX idx_tipo (tipo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci 
COMMENT='Tabela de moedas disponíveis no sistema';

SELECT '✅ Tabela MOEDA criada com sucesso!' AS status;

-- ============================================================================
-- 📍 TABELA 2: CARTEIRA
-- ============================================================================

CREATE TABLE IF NOT EXISTS CARTEIRA (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID único da carteira',
    endereco_publico VARCHAR(255) NOT NULL UNIQUE COMMENT 'Endereço público (chave pública)',
    hash_chave_privada VARCHAR(255) NOT NULL COMMENT 'Hash SHA256 da chave privada (NUNCA em claro)',
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Data de criação da carteira',
    status ENUM('ATIVA', 'BLOQUEADA') NOT NULL DEFAULT 'ATIVA' COMMENT 'Status da carteira',
    
    INDEX idx_endereco (endereco_publico),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci 
COMMENT='Tabela de carteiras digitais dos usuários';

SELECT '✅ Tabela CARTEIRA criada com sucesso!' AS status;

-- ============================================================================
-- 📍 TABELA 3: SALDO_CARTEIRA
-- ============================================================================

CREATE TABLE IF NOT EXISTS SALDO_CARTEIRA (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID único do saldo',
    carteira_id INT NOT NULL COMMENT 'FK: referência para CARTEIRA',
    moeda_id INT NOT NULL COMMENT 'FK: referência para MOEDA',
    saldo DECIMAL(20, 8) NOT NULL DEFAULT 0.00000000 COMMENT 'Saldo com 8 casas decimais',
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Última atualização do saldo',
    
    FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id) ON DELETE CASCADE,
    FOREIGN KEY (moeda_id) REFERENCES MOEDA(id) ON DELETE RESTRICT,
    UNIQUE KEY uk_carteira_moeda (carteira_id, moeda_id),
    
    INDEX idx_carteira (carteira_id),
    INDEX idx_moeda (moeda_id),
    INDEX idx_saldo (saldo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci 
COMMENT='Tabela de saldos por carteira e por moeda';

SELECT '✅ Tabela SALDO_CARTEIRA criada com sucesso!' AS status;

-- ============================================================================
-- 🌱 POPULAÇÃO INICIAL: MOEDAS
-- ============================================================================

INSERT INTO MOEDA (sigla, nome, tipo) VALUES 
('BTC', 'Bitcoin', 'CRYPTO'),
('ETH', 'Ethereum', 'CRYPTO'),
('SOL', 'Solana', 'CRYPTO'),
('USD', 'Dólar Americano', 'FIAT'),
('BRL', 'Real Brasileiro', 'FIAT')
ON DUPLICATE KEY UPDATE 
    nome=VALUES(nome), 
    tipo=VALUES(tipo);

SELECT '✅ Moedas iniciais inseridas!' AS status;
SELECT COUNT(*) as 'Total de moedas' FROM MOEDA;

-- ============================================================================
-- MINI-SPRINT 3: DEPÓSITOS E SAQUES
-- ============================================================================

-- ============================================================================
-- 📍 TABELA 4: DEPOSITO_SAQUE
-- ============================================================================

CREATE TABLE IF NOT EXISTS DEPOSITO_SAQUE (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID único da transação',
    carteira_id INT NOT NULL COMMENT 'FK: referência para CARTEIRA',
    moeda_id INT NOT NULL COMMENT 'FK: referência para MOEDA',
    tipo_movimentacao ENUM('DEPOSITO', 'SAQUE') NOT NULL COMMENT 'Tipo: DEPOSITO ou SAQUE',
    valor DECIMAL(20, 8) NOT NULL COMMENT 'Valor da operação (sem taxa)',
    taxa DECIMAL(20, 8) NOT NULL DEFAULT 0.00000000 COMMENT 'Taxa aplicada (0% para depósito, 1% para saque)',
    valor_liquido DECIMAL(20, 8) NOT NULL COMMENT 'Valor que realmente afeta o saldo',
    data_movimentacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Data/hora da movimentação',
    
    FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id) ON DELETE CASCADE,
    FOREIGN KEY (moeda_id) REFERENCES MOEDA(id) ON DELETE RESTRICT,
    
    INDEX idx_carteira (carteira_id),
    INDEX idx_tipo (tipo_movimentacao),
    INDEX idx_data (data_movimentacao)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci 
COMMENT='Histórico de depósitos e saques';

SELECT '✅ Tabela DEPOSITO_SAQUE criada com sucesso!' AS status;

-- ============================================================================
-- MINI-SPRINT 4: CONVERSÃO ENTRE MOEDAS
-- ============================================================================

-- ============================================================================
-- 📍 TABELA 5: CONVERSAO
-- ============================================================================

CREATE TABLE IF NOT EXISTS CONVERSAO (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID único da conversão',
    carteira_id INT NOT NULL COMMENT 'FK: referência para CARTEIRA',
    moeda_origem_id INT NOT NULL COMMENT 'FK: moeda de origem',
    moeda_destino_id INT NOT NULL COMMENT 'FK: moeda de destino',
    
    valor_origem DECIMAL(20, 8) NOT NULL COMMENT 'Valor debitado da moeda de origem',
    taxa_conversao DECIMAL(20, 8) NOT NULL COMMENT 'Valor da taxa aplicada (2%)',
    valor_destino_liquido DECIMAL(20, 8) NOT NULL COMMENT 'Valor creditado na moeda de destino',
    
    cotacao_utilizada DECIMAL(20, 8) NOT NULL COMMENT 'Cotação obtida da API Coinbase',
    data_conversao TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Data/hora da conversão',
    
    FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id) ON DELETE CASCADE,
    FOREIGN KEY (moeda_origem_id) REFERENCES MOEDA(id) ON DELETE RESTRICT,
    FOREIGN KEY (moeda_destino_id) REFERENCES MOEDA(id) ON DELETE RESTRICT,
    
    INDEX idx_carteira (carteira_id),
    INDEX idx_origem (moeda_origem_id),
    INDEX idx_destino (moeda_destino_id),
    INDEX idx_data (data_conversao)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci 
COMMENT='Histórico de conversões entre moedas';

SELECT '✅ Tabela CONVERSAO criada com sucesso!' AS status;

-- ============================================================================
-- MINI-SPRINT 5: TRANSFERÊNCIA ENTRE CARTEIRAS
-- ============================================================================

-- ============================================================================
-- 📍 TABELA 6: TRANSFERENCIA
-- ============================================================================

CREATE TABLE IF NOT EXISTS TRANSFERENCIA (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID único da transferência',
    carteira_origem_id INT NOT NULL COMMENT 'FK: carteira que envia',
    carteira_destino_id INT NOT NULL COMMENT 'FK: carteira que recebe',
    moeda_id INT NOT NULL COMMENT 'FK: moeda transferida',
    
    valor_transferido DECIMAL(20, 8) NOT NULL COMMENT 'Valor enviado (sem taxa)',
    taxa_transferencia DECIMAL(20, 8) NOT NULL COMMENT 'Valor da taxa (0.5%)',
    valor_liquido_destino DECIMAL(20, 8) NOT NULL COMMENT 'Valor creditado no destino',
    
    data_transferencia TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Data/hora da transferência',
    
    FOREIGN KEY (carteira_origem_id) REFERENCES CARTEIRA(id) ON DELETE CASCADE,
    FOREIGN KEY (carteira_destino_id) REFERENCES CARTEIRA(id) ON DELETE CASCADE,
    FOREIGN KEY (moeda_id) REFERENCES MOEDA(id) ON DELETE RESTRICT,
    
    INDEX idx_origem (carteira_origem_id),
    INDEX idx_destino (carteira_destino_id),
    INDEX idx_moeda (moeda_id),
    INDEX idx_data (data_transferencia)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci 
COMMENT='Histórico de transferências entre carteiras';

SELECT '✅ Tabela TRANSFERENCIA criada com sucesso!' AS status;

-- ============================================================================
-- ✅ FINALIZAÇÃO - VERIFICAÇÃO
-- ============================================================================

SELECT '
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║    ✅ BANCO DE DADOS CRIADO COM SUCESSO!                 ║
║                                                            ║
║    📊 Estatísticas:                                        ║
║    ✓ Banco: wallet_homolog                                ║
║    ✓ Usuário: wallet_api_homolog                          ║
║    ✓ Tabelas: 6                                           ║
║    ✓ Moedas: 5 (BTC, ETH, SOL, USD, BRL)                 ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
' AS '🎉 SUCESSO!';

-- Listar todas as tabelas criadas
SELECT '📋 TABELAS CRIADAS:' AS info;
SHOW TABLES;

-- Listar todas as moedas
SELECT '💰 MOEDAS DISPONÍVEIS:' AS info;
SELECT id, sigla, nome, tipo FROM MOEDA;

-- ============================================================================
-- 🔐 VERIFICAR USUÁRIO E PRIVILÉGIOS
-- ============================================================================

SELECT 'user: wallet_api_homolog' AS '🔑 CREDENCIAIS DE ACESSO:',
       'password: api123' AS info;
       
--