
# Projeto Carteira Digital 🪙

Este projeto é um *template* inicial para implementar uma **API de Carteira Digital** 
na disciplina Projeto Banco de Dados:

- **FastAPI**
- **MySQL**
- **SQLAlchemy (Core, sem ORM)**
- **SQL puro para DDL/DML**
- Integração com API pública da **Coinbase** para conversão de moedas

A carteira permite:

- Criar carteiras (com chave pública e chave privada)
- Ver saldos por moeda (BTC, ETH, SOL, USD)
- Fazer **depósitos**
- Fazer **saques** (com taxa e validação da chave privada)
- Fazer **conversão entre moedas** (usando cotação da Coinbase)
- Fazer **transferência entre carteiras**

---

## 1. Pré-requisitos

Antes de começar, você precisa ter instalado no seu computador:

- Python 3.10+
- MySQL 8+
- git (opcional)

Verifique as versões:

```bash
python --version
mysql --version
```

---

## 2. Clonar ou baixar o projeto

```bash
git clone https://github.com/timotrob/WalletDb_v2.git
cd projeto_carteira_digital
```

Ou extraia o ZIP e abra o terminal dentro da pasta do projeto.

---

## 3. Criar e ativar o ambiente virtual (venv)

### Windows:
```bash
python -m venv venv
.env\Scripts\Activate
```

### Linux/Mac:
```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 5. Criar o banco e usuário no MySQL

Execute:

```sql
SOURCE /sql/DDL_Carteira_Digital.sql;
```

Isso irá:

- Criar o banco `wallet_homolog`
- Criar usuário restrito `wallet_api_homolog`
A Criação das tabelas não está incluindo,
deve ser gerado pelo aluno.

---

## 6. Criar o arquivo `.env`

Crie o arquivo `.env` na raiz do projeto:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=wallet_api_homolog
DB_PASSWORD=????
DB_NAME=wallet_homolog
TAXA_SAQUE_PERCENTUAL=0.01
TAXA_CONVERSAO_PERCENTUAL=0.02
TAXA_TRANSFERENCIA_PERCENTUAL=0.01
PRIVATE_KEY_SIZE=32
PUBLIC_KEY_SIZE=16
```

---

## 7. Estrutura do projeto

```
projeto_carteira_digital/
│
├── api/
│   ├── main.py
│   ├── models/
│   ├── routers/
│   ├── services/
│   └── persistence/
│       │── repositories/
│       └── db.py
│
├── sql/DDL_Carteira_Digital.sql
├── requirements.txt
└── .env
```

---

## 8. Subir a API

```bash
uvicorn api.main:app --reload
```

Acesse:

👉 http://127.0.0.1:8000/docs

---

## 9. Testes básicos

### Criar carteira:
POST /carteiras

### Ver saldo:
GET /carteiras/{endereco}/saldos

### Depósito:
POST /carteiras/{endereco}/depositos

### Saque:
POST /carteiras/{endereco}/saques

### Conversão:
POST /carteiras/{endereco}/conversoes

### Transferência:
POST /carteiras/{endereco_origem}/transferencias

---

## 10. Problemas comuns

- Banco não encontrado → conferir `.env`
- MySQL parado → iniciar serviço
- ImportError → verificar `__init__.py`

---

## 11. Boa implementação! 🚀


## 12. Script SQL



-- -----------------------------------------------------
-- MINI-SPRINT 1: INFRAESTRUTURA (Banco de Dados e Usuário Restrito)
-- -----------------------------------------------------

-- 1. Criação do Banco de Dados de Homologação
CREATE DATABASE IF NOT EXISTS wallet_homolog
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- 2. Criação do Usuário Restrito para a API
-- ATENÇÃO: Em um ambiente de produção real, a senha deve ser mais segura.
CREATE USER IF NOT EXISTS 'wallet_api_homolog'@'%' IDENTIFIED BY 'api123';

-- 3. Concessão de Privilégios DML (SELECT, INSERT, UPDATE, DELETE)
GRANT SELECT, INSERT, UPDATE, DELETE ON wallet_homolog.* TO 'wallet_api_homolog'@'%';

-- 4. Aplicar as mudanças de privilégios
FLUSH PRIVILEGES;

-- 5. Usar o banco de dados para a criação das tabelas
USE wallet_homolog;

-- -----------------------------------------------------
-- MINI-SPRINT 2: CARTEIRA, MOEDAS E SALDOS
-- -----------------------------------------------------

-- 1. Tabela MOEDA
CREATE TABLE IF NOT EXISTS MOEDA (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sigla VARCHAR(10) NOT NULL UNIQUE, -- Ex: BTC, USD
    nome VARCHAR(50) NOT NULL,
    tipo ENUM('CRYPTO', 'FIAT') NOT NULL, -- CRYPTO ou FIAT
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Tabela CARTEIRA
CREATE TABLE IF NOT EXISTS CARTEIRA (
    id INT AUTO_INCREMENT PRIMARY KEY,
    endereco_publico VARCHAR(255) NOT NULL UNIQUE, -- Chave pública (endereço)
    hash_chave_privada VARCHAR(255) NOT NULL, -- Hash da chave privada (NUNCA a chave em texto puro)
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status ENUM('ATIVA', 'BLOQUEADA') NOT NULL DEFAULT 'ATIVA'
);

-- 3. Tabela SALDO_CARTEIRA
CREATE TABLE IF NOT EXISTS SALDO_CARTEIRA (
    id INT AUTO_INCREMENT PRIMARY KEY,
    carteira_id INT NOT NULL,
    moeda_id INT NOT NULL,
    saldo DECIMAL(20, 8) NOT NULL DEFAULT 0.00000000, -- Saldo com precisão para criptomoedas
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id),
    FOREIGN KEY (moeda_id) REFERENCES MOEDA(id),
    
    UNIQUE KEY uk_carteira_moeda (carteira_id, moeda_id)
);

-- 4. População Inicial da Tabela MOEDA
INSERT INTO MOEDA (sigla, nome, tipo) VALUES
('BTC', 'Bitcoin', 'CRYPTO'),
('ETH', 'Ethereum', 'CRYPTO'),
('SOL', 'Solana', 'CRYPTO'),
('USD', 'Dólar Americano', 'FIAT'),
('BRL', 'Real Brasileiro', 'FIAT')
ON DUPLICATE KEY UPDATE nome=VALUES(nome);

-- -----------------------------------------------------
-- MINI-SPRINT 3: DEPÓSITOS E SAQUES
-- -----------------------------------------------------

-- 1. Tabela DEPOSITO_SAQUE
CREATE TABLE IF NOT EXISTS DEPOSITO_SAQUE (
    id INT AUTO_INCREMENT PRIMARY KEY,
    carteira_id INT NOT NULL,
    moeda_id INT NOT NULL,
    tipo_movimentacao ENUM('DEPOSITO', 'SAQUE') NOT NULL,
    valor DECIMAL(20, 8) NOT NULL, -- Valor da operação (sem taxa)
    taxa DECIMAL(20, 8) NOT NULL DEFAULT 0.00000000, -- Taxa aplicada (0 para depósito)
    valor_liquido DECIMAL(20, 8) NOT NULL, -- Valor que realmente afeta o saldo
    data_movimentacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id),
    FOREIGN KEY (moeda_id) REFERENCES MOEDA(id)
);

-- -----------------------------------------------------
-- MINI-SPRINT 4: CONVERSÃO ENTRE MOEDAS
-- -----------------------------------------------------

-- 1. Tabela CONVERSAO
CREATE TABLE IF NOT EXISTS CONVERSAO (
    id INT AUTO_INCREMENT PRIMARY KEY,
    carteira_id INT NOT NULL,
    moeda_origem_id INT NOT NULL,
    moeda_destino_id INT NOT NULL,
    
    valor_origem DECIMAL(20, 8) NOT NULL, -- Valor debitado da moeda de origem
    taxa_conversao DECIMAL(20, 8) NOT NULL, -- Valor da taxa aplicada
    valor_destino_liquido DECIMAL(20, 8) NOT NULL, -- Valor creditado na moeda de destino
    
    cotacao_utilizada DECIMAL(20, 8) NOT NULL, -- Cotação obtida da API da Coinbase
    data_conversao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (carteira_id) REFERENCES CARTEIRA(id),
    FOREIGN KEY (moeda_origem_id) REFERENCES MOEDA(id),
    FOREIGN KEY (moeda_destino_id) REFERENCES MOEDA(id)
);

-- -----------------------------------------------------
-- MINI-SPRINT 5: TRANSFERÊNCIA ENTRE CARTEIRAS
-- -----------------------------------------------------

-- 1. Tabela TRANSFERENCIA
CREATE TABLE IF NOT EXISTS TRANSFERENCIA (
    id INT AUTO_INCREMENT PRIMARY KEY,
    carteira_origem_id INT NOT NULL,
    carteira_destino_id INT NOT NULL,
    moeda_id INT NOT NULL, -- A moeda que está sendo transferida
    
    valor_transferido DECIMAL(20, 8) NOT NULL, -- Valor que o usuário solicitou transferir
    taxa_transferencia DECIMAL(20, 8) NOT NULL, -- Valor da taxa debitada da origem
    valor_liquido_destino DECIMAL(20, 8) NOT NULL, -- Valor que a carteira destino recebe
    
    data_transferencia TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (carteira_origem_id) REFERENCES CARTEIRA(id),
    FOREIGN KEY (carteira_destino_id) REFERENCES CARTEIRA(id),
    FOREIGN KEY (moeda_id) REFERENCES MOEDA(id)
);



