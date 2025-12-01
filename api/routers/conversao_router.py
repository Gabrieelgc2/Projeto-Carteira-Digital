from fastapi import APIRouter, HTTPException

from api.models.carteira_models import ConversaoRequest, ConversaoResponse
from api.services.conversao_service import ConversaoService

router = APIRouter(tags=["Conversões"])


@router.post("/carteiras/{endereco}/conversoes", response_model=ConversaoResponse, status_code=201)
async def converter(endereco: str, body: ConversaoRequest):
    """Converte saldo entre moedas usando cotação real (taxa 2%)"""
    try:
        service = ConversaoService()
        result = await service.converter(
            endereco_publico=endereco,
            id_moeda_origem=body.id_moeda_origem,
            id_moeda_destino=body.id_moeda_destino,
            valor=body.valor,
            chave_privada=body.chave_privada,
            taxa=0.02
        )
        if not result:
            raise ValueError("Falha ao realizar conversão")
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))