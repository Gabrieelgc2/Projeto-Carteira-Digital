from fastapi import APIRouter, HTTPException
from typing import List

from api.models.carteira_models import (
    CarteiraCriada,
    CarteiraInfo,
    ListaSaldosCarteira,
    DepositoRequest,
    DepositoResponse,
    SaqueRequest,
    SaqueResponse,
    ConversaoRequest,
    ConversaoResponse,
    TransferenciaRequest,
    TransferenciaResponse,
    ErrorResponse,
)
from api.services.all_services_novo import (
    CarteiraService,
    DepositoSaqueService,
    ConversaoService,
    TransferenciaService,
)
router = APIRouter(prefix="/carteiras", tags=["Carteiras"])


# ============================================================================
# MINI-SPRINT 2: Endpoints de Carteira, Moeda e Saldo
# ============================================================================

@router.post("", response_model=CarteiraCriada, status_code=201)
def criar_carteira():
    """Cria uma nova carteira digital com saldos iniciais em zero"""
    try:
        service = CarteiraService()
        return service.criar_carteira()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{endereco}", response_model=CarteiraInfo)
def obter_carteira(endereco: str):
    """Obtém informações de uma carteira (sem chave privada)"""
    try:
        service = CarteiraService()
        return service.obter_carteira(endereco)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{endereco}/saldos", response_model=ListaSaldosCarteira)
def obter_saldos(endereco: str):
    """Obtém todos os saldos de uma carteira"""
    try:
        service = CarteiraService()
        return service.obter_saldos(endereco)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# MINI-SPRINT 3: Endpoints de Depósitos e Saques
# ============================================================================

@router.post("/{endereco}/depositos", response_model=DepositoResponse, status_code=201)
def depositar(endereco: str, body: DepositoRequest):
    """Realiza um depósito (sem taxa)"""
    try:
        service = DepositoSaqueService()
        return service.depositar(endereco, body.id_moeda, body.valor)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{endereco}/saques", response_model=SaqueResponse, status_code=201)
def sacar(endereco: str, body: SaqueRequest):
    """Realiza um saque (com taxa de 1%)"""
    try:
        service = DepositoSaqueService()
        return service.sacar(endereco, body.id_moeda, body.valor, body.chave_privada)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# MINI-SPRINT 4: Endpoints de Conversão
# ============================================================================

@router.post("/{endereco}/conversoes", response_model=ConversaoResponse, status_code=201)
async def converter(endereco: str, body: ConversaoRequest):
    """Converte saldo entre moedas usando cotação real da Coinbase (taxa 2%)"""
    try:
        service = ConversaoService()
        return await service.converter(
            endereco,
            body.id_moeda_origem,
            body.id_moeda_destino,
            body.valor,
            body.chave_privada,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# MINI-SPRINT 5: Endpoints de Transferência
# ============================================================================

@router.post("/{endereco_origem}/transferencias", response_model=TransferenciaResponse, status_code=201)
def transferir(endereco_origem: str, body: TransferenciaRequest):
    """Transfere fundos entre carteiras (taxa 0.5% na origem)"""
    try:
        service = TransferenciaService()
        return service.transferir(
            endereco_origem,
            body.endereco_destino,
            body.id_moeda,
            body.valor,
            body.chave_privada,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


