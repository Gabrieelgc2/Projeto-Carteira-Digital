from fastapi import APIRouter, HTTPException

from api.models.carteira_models import SaqueRequest, SaqueResponse
from api.services.deposito_saque_service import DepositoSaqueService

router = APIRouter(tags=["Saques"])


@router.post("/carteiras/{endereco}/saques", response_model=SaqueResponse, status_code=201)
def sacar(endereco: str, body: SaqueRequest):
    """Realiza um saque de uma carteira (com taxa de 1%)"""
    try:
        service = DepositoSaqueService()
        result = service.sacar(
            endereco_publico=endereco,
            id_moeda=body.id_moeda,
            valor=body.valor,
            chave_privada=body.chave_privada,
            taxa=0.01
        )
        if not result:
            raise ValueError("Falha ao realizar saque")
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))