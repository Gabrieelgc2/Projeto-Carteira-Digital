from typing import Literal
from datetime import  datetime
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ============================================================================
# MINI-SPRINT 1: Modelos básicos
# ============================================================================

class CarteiraCriada(BaseModel):
    """Resposta ao criar uma carteira - retorna endereco + chave privada"""
    endereco_publico: str = Field(..., description="Endereço único da carteira")
    chave_privada: str = Field(..., description="Chave privada em claro (apenas na criação)")
    data_criacao: datetime = Field(..., description="Data/hora da criação")
    status: str = Field(default="ativa", description="Status da carteira")


class CarteiraInfo(BaseModel): # Pra que saber
    """Informações de uma carteira (sem chave privada)"""
    endereco_publico: str
    data_criacao: datetime
    status: str
    hash_chave_privada: Optional[str] = None


# ============================================================================
# MINI-SPRINT 2: Carteira, Moeda e Saldo
# ============================================================================

# (Modelos de moeda removidos — funcionalidade extraída do projeto)


class SaldoCarteira(BaseModel):
    """Saldo de uma moeda em uma carteira"""
    endereco_publico: str
    id_moeda: int
    sigla: str = Field(..., alias="simbolo", description="BTC, ETH, SOL, USD, BRL")
    saldo: float = Field(..., ge=0, description="Saldo disponível")
    data_atualizacao: datetime = Field(..., alias="ultima_atualizacao")
    
    class Config:
        populate_by_name = True


class ListaSaldosCarteira(BaseModel):
    """Lista de saldos de uma carteira"""
    endereco_publico: str
    saldos: list[SaldoCarteira]


# ============================================================================
# MINI-SPRINT 3: Depósitos e Saques
# ============================================================================

class DepositoRequest(BaseModel):
    """Request para criar um depósito"""
    id_moeda: int = Field(..., description="ID da moeda (1=BTC, 2=ETH, 3=SOL, 4=USD)")
    valor: float = Field(..., gt=0, description="Valor a depositar")


class DepositoResponse(BaseModel):
    """Response de um depósito realizado"""
    id_transacao: int
    endereco_publico: str = Field(..., alias="endereco_carteira")
    tipo: str = "DEPOSITO"
    id_moeda: int
    simbolo: str
    valor: float
    saldo_novo: float
    data_transacao: datetime
    status: str
    
    class Config:
        populate_by_name = True


class SaqueRequest(BaseModel):
    """Request para realizar um saque"""
    id_moeda: int
    valor: float = Field(..., gt=0, description="Valor a sacar")
    chave_privada: str = Field(..., description="Chave privada para validação")


class SaqueResponse(BaseModel):
    """Response de um saque realizado"""
    id_transacao: int
    endereco_publico: str = Field(..., alias="endereco_carteira")
    tipo: str = "SAQUE"
    id_moeda: int
    simbolo: str
    valor_solicitado: float
    taxa_saque: float
    valor_total_debitado: float
    saldo_novo: float
    data_transacao: datetime
    status: str
    
    class Config:
        populate_by_name = True


# ============================================================================
# MINI-SPRINT 4: Conversão entre Moedas
# ============================================================================

class ConversaoRequest(BaseModel):
    """Request para converter entre moedas"""
    id_moeda_origem: int = Field(..., description="Moeda de origem")
    id_moeda_destino: int = Field(..., description="Moeda de destino")
    valor: float = Field(..., gt=0, description="Valor a converter")
    chave_privada: str = Field(..., description="Chave privada para validação")


class ConversaoResponse(BaseModel):
    """Response de uma conversão realizada"""
    id_conversao: int
    endereco_publico: str = Field(..., alias="endereco_carteira")
    moeda_origem: str
    moeda_destino: str
    valor_origem: float
    cotacao_atual: float
    taxa_conversao: float
    valor_destino: float
    saldo_origem_novo: float
    saldo_destino_novo: float
    data_conversao: datetime
    status: str
    
    class Config:
        populate_by_name = True


# ============================================================================
# MINI-SPRINT 5: Transferência entre Carteiras
# ============================================================================

class TransferenciaRequest(BaseModel):
    """Request para transferir entre carteiras"""
    endereco_destino: str = Field(..., description="Endereço da carteira destinatária")
    id_moeda: int = Field(..., description="Moeda a transferir")
    valor: float = Field(..., gt=0, description="Valor a transferir")
    chave_privada: str = Field(..., description="Chave privada para validação")


class TransferenciaResponse(BaseModel):
    """Response de uma transferência realizada"""
    id_transferencia: int
    endereco_origem: str
    endereco_destino: str
    id_moeda: int
    simbolo: str
    valor_transferido: float
    taxa_transferencia: float
    valor_debitado_origem: float
    valor_creditado_destino: float
    data_transferencia: datetime
    status: str


# ============================================================================
# Modelos de Erro
# ============================================================================

class ErrorResponse(BaseModel):
    """Resposta de erro padrão"""
    detail: str



class Carteira(BaseModel):
    endereco_publico: str
    data_criacao: datetime
    status: Literal["ATIVA","BLOQUEADA"]

class CarteiraCriada(Carteira):
    chave_privada: str
    data_criacao: datetime
    status: Literal["ATIVA","BLOQUEADA"]

class CarteiraCriada(Carteira):
    chave_privada: str