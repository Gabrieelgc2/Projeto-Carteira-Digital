from typing import Dict, Any
import httpx

from api.persistence.repositories.carteira_repository_novo import CarteiraRepository, MoedaRepository
from api.persistence.repositories.transacoes_repository_novo import ConversaoRepository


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