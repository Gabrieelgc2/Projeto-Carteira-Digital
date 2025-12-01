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



### Criação do banco de dados(SQL WORKBENCH):
-- 
1. Criação do Banco de Dados de Homologação CREATE DATABASE IF NOT EXISTS wallet_homolog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 
2. Criação do Usuário Restrito para a API -- ATENÇÃO: Em um ambiente de produção real, a senha deve ser mais segura. CREATE USER IF NOT EXISTS 'wallet_api_homolog'@'%' IDENTIFIED BY 'api123';

-- 
3. Concessão de Privilégios DML (SELECT, INSERT, UPDATE, DELETE) GRANT SELECT, INSERT, UPDATE, DELETE ON wallet_homolog.* TO 'wallet_api_homolog'@'%';

-- 
4. Aplicar as mudanças de privilégios FLUSH PRIVILEGES;

-- 
5. Usar o banco de dados para a criação das tabelas USE wallet_homolog;

## MINI-SPRINT 2: CARTEIRA, MOEDAS E SALDOS

-- 
1. Tabela MOEDA CREATE TABLE IF NOT EXISTS MOEDA ( id INT AUTO_INCREMENT PRIMARY KEY, sigla VARCHAR(10) NOT NULL UNIQUE, -- Ex: BTC, USD nome VARCHAR(50) NOT NULL, tipo ENUM('CRYPTO', 'FIAT') NOT NULL, -- CRYPTO ou FIAT data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP );

-- 
2. Tabela CARTEIRA CREATE TABLE IF NOT EXISTS CARTEIRA ( id INT AUTO_INCREMENT PRIMARY KEY, endereco_publico VARCHAR(255) NOT NULL UNIQUE, -- Chave pública (endereço) hash_chave_privada VARCHAR(255) NOT NULL, -- Hash da chave privada (NUNCA a chave em texto puro) data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP, status ENUM('ATIVA', 'BLOQUEADA') NOT NULL DEFAULT 'ATIVA' );

-- 
3. Tabela SALDO_CARTEIRA CREATE TABLE IF NOT EXISTS SALDO_CARTEIRA ( id INT AUTO_INCREMENT PRIMARY KEY, carteira_id INT NOT NULL, moeda_id INT NOT NULL, saldo DECIMAL(20, 8) NOT NULL DEFAULT 0.00000000, -- Saldo com precisão para criptomoedas data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id),
FOREIGN KEY (moeda_id) REFERENCES MOEDA(id),

UNIQUE KEY uk_carteira_moeda (carteira_id, moeda_id)
);

-- 
4. População Inicial da Tabela MOEDA INSERT INTO MOEDA (sigla, nome, tipo) VALUES ('BTC', 'Bitcoin', 'CRYPTO'), ('ETH', 'Ethereum', 'CRYPTO'), ('SOL', 'Solana', 'CRYPTO'), ('USD', 'Dólar Americano', 'FIAT'), ('BRL', 'Real Brasileiro', 'FIAT') ON DUPLICATE KEY UPDATE nome=VALUES(nome);

 ## MINI-SPRINT 3: DEPÓSITOS E SAQUES

-- 
1. Tabela DEPOSITO_SAQUE CREATE TABLE IF NOT EXISTS DEPOSITO_SAQUE ( id INT AUTO_INCREMENT PRIMARY KEY, carteira_id INT NOT NULL, moeda_id INT NOT NULL, tipo_movimentacao ENUM('DEPOSITO', 'SAQUE') NOT NULL, valor DECIMAL(20, 8) NOT NULL, -- Valor da operação (sem taxa) taxa DECIMAL(20, 8) NOT NULL DEFAULT 0.00000000, -- Taxa aplicada (0 para depósito) valor_liquido DECIMAL(20, 8) NOT NULL, -- Valor que realmente afeta o saldo data_movimentacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id),
FOREIGN KEY (moeda_id) REFERENCES MOEDA(id)
);

## MINI-SPRINT 4: CONVERSÃO ENTRE MOEDAS

-- 
1. Tabela CONVERSAO CREATE TABLE IF NOT EXISTS CONVERSAO ( id INT AUTO_INCREMENT PRIMARY KEY, carteira_id INT NOT NULL, moeda_origem_id INT NOT NULL, moeda_destino_id INT NOT NULL,

valor_origem DECIMAL(20, 8) NOT NULL, -- Valor debitado da moeda de origem
taxa_conversao DECIMAL(20, 8) NOT NULL, -- Valor da taxa aplicada
valor_destino_liquido DECIMAL(20, 8) NOT NULL, -- Valor creditado na moeda de destino

cotacao_utilizada DECIMAL(20, 8) NOT NULL, -- Cotação obtida da API da Coinbase
data_conversao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id),
FOREIGN KEY (moeda_origem_id) REFERENCES MOEDA(id),
FOREIGN KEY (moeda_destino_id) REFERENCES MOEDA(id)
);

## MINI-SPRINT 5: TRANSFERÊNCIA ENTRE CARTEIRAS

-- 
1. Tabela TRANSFERENCIA CREATE TABLE IF NOT EXISTS TRANSFERENCIA ( id INT AUTO_INCREMENT PRIMARY KEY, carteira_origem_id INT NOT NULL, carteira_destino_id INT NOT NULL, moeda_id INT NOT NULL, -- A moeda que está sendo transferida

valor_transferido DECIMAL(20, 8) NOT NULL, -- Valor que o usuário solicitou transferir
taxa_transferencia DECIMAL(20, 8) NOT NULL, -- Valor da taxa debitada da origem
valor_liquido_destino DECIMAL(20, 8) NOT NULL, -- Valor que a carteira destino recebe

data_transferencia TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

FOREIGN KEY (carteira_origem_id) REFERENCES CARTEIRA(id),
FOREIGN KEY (carteira_destino_id) REFERENCES CARTEIRA(id),
FOREIGN KEY (moeda_id) REFERENCES MOEDA(id)

---