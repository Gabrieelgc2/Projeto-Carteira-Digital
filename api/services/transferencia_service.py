from typing import Dict, Any

from api.persistence.repositories.carteira_repository_novo import CarteiraRepository, MoedaRepository
from api.persistence.repositories.transacoes_repository_novo import TransferenciaRepository


class TransferenciaService:
    """Serviço de lógica para transferências entre carteiras"""

    def __init__(self):
        self.carteira_repo = CarteiraRepository()
        self.transferencia_repo = TransferenciaRepository()
        self.moeda_repo = MoedaRepository()

    def transferir(
        self,
        endereco_origem: str,
        endereco_destino: str,
        id_moeda: int,
        valor: float,
        chave_privada: str,
        taxa: float = 0.005
    ) -> Dict[str, Any]:
        """Realiza uma transferência entre carteiras"""
        # Validar chaves
        if not self.carteira_repo.validar_chave_privada(endereco_origem, chave_privada):
            raise ValueError("Chave privada inválida")

        # Validar carteiras
        carteira_origem = self.carteira_repo.obter_por_endereco(endereco_origem)
        carteira_destino = self.carteira_repo.obter_por_endereco(endereco_destino)

        if not carteira_origem:
            raise ValueError(f"Carteira origem {endereco_origem} não encontrada")

        if not carteira_destino:
            raise ValueError(f"Carteira destino {endereco_destino} não encontrada")

        carteira_origem_id = carteira_origem["id"]
        carteira_destino_id = carteira_destino["id"]

        # Validar moeda
        moeda = self.moeda_repo.obter_por_id(id_moeda)
        if not moeda:
            raise ValueError(f"Moeda {id_moeda} não existe")

        # Validar valor
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")

        # Obter saldos
        saldo_origem = self.carteira_repo.obter_saldo(endereco_origem, id_moeda)
        saldo_destino = self.carteira_repo.obter_saldo(endereco_destino, id_moeda)

        if not saldo_origem:
            raise ValueError("Saldo de origem não inicializado")

        if not saldo_destino:
            raise ValueError("Saldo de destino não inicializado")

        valor_taxa = valor * taxa
        valor_total = valor + valor_taxa

        if float(saldo_origem["saldo"]) < valor_total:
            raise ValueError(f"Saldo insuficiente. Disponível: {saldo_origem['saldo']}, Necessário: {valor_total}")

        # Atualizar saldos
        self.carteira_repo.atualizar_saldo(endereco_origem, id_moeda, float(saldo_origem["saldo"]) - valor_total)
        self.carteira_repo.atualizar_saldo(endereco_destino, id_moeda, float(saldo_destino["saldo"]) + valor)

        # Registrar transferência
        transferencia = self.transferencia_repo.registrar_transferencia(
            carteira_origem_id,
            carteira_destino_id,
            id_moeda,
            valor,
            taxa
        )

        return {
            "id_transferencia": transferencia.get("id"),
            "endereco_origem": endereco_origem,
            "endereco_destino": endereco_destino,
            "id_moeda": id_moeda,
            "simbolo": moeda["sigla"],
            "valor_transferido": valor,
            "taxa_transferencia": valor_taxa,
            "valor_debitado_origem": valor_total,
            "valor_creditado_destino": valor,
            "data_transferencia": transferencia.get("data_transferencia"),
            "status": "concluído",
        }