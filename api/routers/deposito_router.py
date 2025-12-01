from fastapi import APIRouter, HTTPException

from api.models.carteira_models import DepositoRequest, DepositoResponse
from api.services.deposito_saque_service import DepositoSaqueService

router = APIRouter(tags=["Depósitos"])


@router.post("/carteiras/{endereco}/depositos", response_model=DepositoResponse, status_code=201)
def depositar(endereco: str, body: DepositoRequest):
    """Realiza um depósito em uma carteira (sem taxa)"""
    try:
        service = DepositoSaqueService()
        result = service.depositar(endereco, body.id_moeda, body.valor)
        if not result:
            raise ValueError("Falha ao realizar depósito")
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))