from fastapi import APIRouter, HTTPException

from api.models.carteira_models import TransferenciaRequest, TransferenciaResponse
from api.services.transferencia_service import TransferenciaService

router = APIRouter(tags=["Transferências"])


@router.post("/carteiras/{endereco}/transferencias", response_model=TransferenciaResponse, status_code=201)
def transferir(endereco: str, body: TransferenciaRequest):
    """Transfere fundos entre carteiras (taxa 0.5%)"""
    try:
        service = TransferenciaService()
        result = service.transferir(
            endereco_origem=endereco,
            endereco_destino=body.endereco_destino,
            id_moeda=body.id_moeda,
            valor=body.valor,
            chave_privada=body.chave_privada,
            taxa=0.005
        )
        if not result:
            raise ValueError("Falha ao realizar transferência")
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))