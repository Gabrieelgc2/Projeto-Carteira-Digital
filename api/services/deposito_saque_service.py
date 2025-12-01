from typing import Dict, Any

from api.persistence.repositories.carteira_repository_novo import CarteiraRepository, MoedaRepository
from api.persistence.repositories.transacoes_repository_novo import DepositoSaqueRepository


class DepositoSaqueService:
    """Serviço de lógica para depósitos e saques"""

    def __init__(self):
        self.carteira_repo = CarteiraRepository()
        self.transacao_repo = DepositoSaqueRepository()
        self.moeda_repo = MoedaRepository()

    def depositar(self, endereco_publico: str, id_moeda: int, valor: float) -> Dict[str, Any]:
        """Realiza um depósito"""
        # Validar carteira
        carteira = self.carteira_repo.obter_por_endereco(endereco_publico)
        if not carteira:
            raise ValueError(f"Carteira {endereco_publico} não encontrada")

        carteira_id = carteira["id"]

        # Validar moeda
        moeda = self.moeda_repo.obter_por_id(id_moeda)
        if not moeda:
            raise ValueError(f"Moeda {id_moeda} não existe")

        # Validar valor
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")

        # Obter saldo atual
        saldo_atual = self.carteira_repo.obter_saldo(endereco_publico, id_moeda)
        if not saldo_atual:
            raise ValueError(f"Saldo não inicializado para moeda {id_moeda}")

        novo_saldo = float(saldo_atual["saldo"]) + valor

        # Atualizar saldo
        self.carteira_repo.atualizar_saldo(endereco_publico, id_moeda, novo_saldo)

        # Registrar transação
        transacao = self.transacao_repo.registrar_deposito(carteira_id, id_moeda, valor)

        return {
            "id_transacao": transacao.get("id"),
            "endereco_carteira": endereco_publico,
            "tipo": "DEPOSITO",
            "id_moeda": id_moeda,
            "simbolo": moeda["sigla"],
            "valor": valor,
            "saldo_novo": novo_saldo,
            "data_transacao": transacao.get("data_movimentacao"),
            "status": "concluído",
        }

    def sacar(self, endereco_publico: str, id_moeda: int, valor: float, chave_privada: str, taxa: float = 0.01) -> Dict[str, Any]:
        """Realiza um saque"""
        # Validar chave privada
        if not self.carteira_repo.validar_chave_privada(endereco_publico, chave_privada):
            raise ValueError("Chave privada inválida")

        # Validar moeda
        moeda = self.moeda_repo.obter_por_id(id_moeda)
        if not moeda:
            raise ValueError(f"Moeda {id_moeda} não existe")

        # Validar valor
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")

        # Obter carteira ID
        carteira = self.carteira_repo.obter_por_endereco(endereco_publico)
        if not carteira:
            raise ValueError(f"Carteira {endereco_publico} não encontrada")

        carteira_id = carteira["id"]

        # Obter saldo atual
        saldo_atual = self.carteira_repo.obter_saldo(endereco_publico, id_moeda)
        if not saldo_atual:
            raise ValueError(f"Saldo não inicializado para moeda {id_moeda}")

        valor_taxa = valor * taxa
        valor_total = valor + valor_taxa

        if float(saldo_atual["saldo"]) < valor_total:
            raise ValueError(f"Saldo insuficiente. Disponível: {saldo_atual['saldo']}, Necessário: {valor_total}")

        novo_saldo = float(saldo_atual["saldo"]) - valor_total

        # Atualizar saldo
        self.carteira_repo.atualizar_saldo(endereco_publico, id_moeda, novo_saldo)

        # Registrar transação
        transacao = self.transacao_repo.registrar_saque(carteira_id, id_moeda, valor, taxa)

        return {
            "id_transacao": transacao.get("id"),
            "endereco_carteira": endereco_publico,
            "tipo": "SAQUE",
            "id_moeda": id_moeda,
            "simbolo": moeda["sigla"],
            "valor_solicitado": valor,
            "taxa_saque": valor_taxa,
            "valor_total_debitado": valor_total,
            "saldo_novo": novo_saldo,
            "data_transacao": transacao.get("data_movimentacao"),
            "status": "concluído",
        }