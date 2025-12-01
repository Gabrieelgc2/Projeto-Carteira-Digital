from fastapi import APIRouter, HTTPException, Depends
from typing import List

from api.services.carteira_service import CarteiraService
from api.persistence.repositories.carteira_repository import CarteiraRepository
from api.models.carteira_models import Carteira, CarteiraCriada, CarteiraInfo, ListaSaldosCarteira

router = APIRouter(prefix="/carteiras", tags=["Carteiras"])


def get_carteira_service() -> CarteiraService:
    repo = CarteiraRepository()
    return CarteiraService(repo)


@router.post("", response_model=CarteiraCriada, status_code=201)
def criar_carteira(
    service: CarteiraService = Depends(get_carteira_service),
) -> CarteiraCriada:
    """
    Cria uma nova carteira digital com saldos iniciais em zero.
    Retorna endereço público e chave privada (apenas nesta resposta).
    """
    try:
        return service.criar_carteira()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("", response_model=List[Carteira])
def listar_carteiras(service: CarteiraService = Depends(get_carteira_service)):
    """Lista todas as carteiras cadastradas"""
    try:
        return service.listar()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{endereco}", response_model=CarteiraInfo)
def obter_carteira(
    endereco: str,
    service: CarteiraService = Depends(get_carteira_service),
):
    """Obtém informações de uma carteira (sem chave privada)"""
    try:
        return service.buscar_por_endereco(endereco)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{endereco}/saldos", response_model=ListaSaldosCarteira)
def obter_saldos(
    endereco: str,
    service: CarteiraService = Depends(get_carteira_service),
):
    """Obtém todos os saldos de uma carteira"""
    try:
        saldos = service.obter_saldos(endereco)
        return {
            "endereco_publico": endereco,
            "saldos": saldos
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{endereco}", response_model=Carteira)
def bloquear_carteira(
    endereco: str,
    service: CarteiraService = Depends(get_carteira_service),
):
    """Bloqueia uma carteira"""
    try:
        return service.bloquear(endereco)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))