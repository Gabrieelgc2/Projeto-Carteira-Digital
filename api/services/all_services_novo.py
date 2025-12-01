from typing import Dict, Any, List, Optional
import httpx

from api.persistence.repositories.carteira_repository_novo import CarteiraRepository, MoedaRepository
from api.persistence.repositories.transacoes_repository_novo import (
    DepositoSaqueRepository,
    ConversaoRepository,
    TransferenciaRepository,
)


class CarteiraService:
    """Serviço de lógica de negócio para carteiras"""

    def __init__(self, repo: Optional[CarteiraRepository] = None):
        self.repo = repo or CarteiraRepository()
        self.moeda_repo = MoedaRepository()

    def criar_carteira(self) -> Dict[str, Any]:
        """Cria uma nova carteira com saldos iniciais"""
        return self.repo.criar()

    def obter_carteira(self, endereco_publico: str) -> Dict[str, Any]:
        """Obtém informações de uma carteira"""
        carteira = self.repo.obter_por_endereco(endereco_publico)
        if not carteira:
            raise ValueError(f"Carteira {endereco_publico} não encontrada")
        return carteira

    def obter_saldos(self, endereco_publico: str) -> Dict[str, Any]:
        """Obtém todos os saldos de uma carteira"""
        # Validar que a carteira existe
        self.obter_carteira(endereco_publico)
        
        saldos = self.repo.listar_saldos(endereco_publico)
        return {
            "endereco_publico": endereco_publico,
            "saldos": saldos,
        }

    def validar_chave_privada(self, endereco_publico: str, chave_privada: str) -> bool:
        """Valida a chave privada de uma carteira"""
        return self.repo.validar_chave_privada(endereco_publico, chave_privada)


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


class ConversaoService:
    """Serviço de lógica para conversão entre moedas"""

    def __init__(self):
        self.carteira_repo = CarteiraRepository()
        self.conversao_repo = ConversaoRepository()
        self.moeda_repo = MoedaRepository()

    async def obter_cotacao(self, simbolo_origem: str, simbolo_destino: str) -> float:
        """Obtém cotação real da API Coinbase"""
        try:
            async with httpx.AsyncClient() as client:
                # Usar endpoint público da Coinbase (sem chave)
                url = f"https://api.coinbase.com/v2/exchange-rates?currency={simbolo_origem}"
                response = await client.get(url, timeout=5.0)
                
                if response.status_code != 200:
                    raise ValueError("Erro ao obter cotação")

                data = response.json()
                cotacao = float(data["data"]["rates"].get(simbolo_destino, 1.0))
                return cotacao
        except Exception as e:
            raise ValueError(f"Erro ao obter cotação: {str(e)}")

    async def converter(
        self,
        endereco_publico: str,
        id_moeda_origem: int,
        id_moeda_destino: int,
        valor: float,
        chave_privada: str,
        taxa: float = 0.02
    ) -> Dict[str, Any]:
        """Realiza uma conversão entre moedas"""
        # Validar chave privada
        if not self.carteira_repo.validar_chave_privada(endereco_publico, chave_privada):
            raise ValueError("Chave privada inválida")

        # Validar moedas
        moeda_origem = self.moeda_repo.obter_por_id(id_moeda_origem)
        moeda_destino = self.moeda_repo.obter_por_id(id_moeda_destino)

        if not moeda_origem or not moeda_destino:
            raise ValueError("Moeda inválida")

        if id_moeda_origem == id_moeda_destino:
            raise ValueError("Não é possível converter para a mesma moeda")

        # Validar valor
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")

        # Obter carteira e ID
        carteira = self.carteira_repo.obter_por_endereco(endereco_publico)
        if not carteira:
            raise ValueError(f"Carteira {endereco_publico} não encontrada")

        carteira_id = carteira["id"]

        # Obter saldo da moeda de origem
        saldo_origem = self.carteira_repo.obter_saldo(endereco_publico, id_moeda_origem)
        if not saldo_origem or float(saldo_origem["saldo"]) < valor:
            raise ValueError("Saldo insuficiente na moeda de origem")

        # Obter cotação
        cotacao = await self.obter_cotacao(moeda_origem["sigla"], moeda_destino["sigla"])

        # Calcular valor de destino com taxa
        valor_destino = (valor * cotacao) * (1 - taxa)

        # Obter saldo de destino
        saldo_destino = self.carteira_repo.obter_saldo(endereco_publico, id_moeda_destino)

        # Atualizar saldos
        self.carteira_repo.atualizar_saldo(endereco_publico, id_moeda_origem, float(saldo_origem["saldo"]) - valor)
        self.carteira_repo.atualizar_saldo(
            endereco_publico, 
            id_moeda_destino, 
            (float(saldo_destino["saldo"]) if saldo_destino else 0) + valor_destino
        )

        # Registrar conversão
        conversao = self.conversao_repo.registrar_conversao(
            carteira_id,
            id_moeda_origem,
            id_moeda_destino,
            valor,
            cotacao,
            taxa
        )

        return {
            "id_conversao": conversao.get("id"),
            "endereco_carteira": endereco_publico,
            "moeda_origem": moeda_origem["sigla"],
            "moeda_destino": moeda_destino["sigla"],
            "valor_origem": valor,
            "cotacao_atual": cotacao,
            "taxa_conversao": taxa,
            "valor_destino": valor_destino,
            "saldo_origem_novo": float(saldo_origem["saldo"]) - valor,
            "saldo_destino_novo": (float(saldo_destino["saldo"]) if saldo_destino else 0) + valor_destino,
            "data_conversao": conversao.get("data_conversao"),
            "status": "concluído",
        }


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
