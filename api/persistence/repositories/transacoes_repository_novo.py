from typing import Dict, Any, Optional, List
from datetime import datetime

from sqlalchemy import text

from api.persistence.db import get_connection


class DepositoSaqueRepository:
    """Acesso a dados de depósitos e saques - novo schema"""

    def registrar_deposito(
        self, 
        carteira_id: int,
        id_moeda: int, 
        valor: float
    ) -> Dict[str, Any]:
        """Registra um depósito (sem taxa)"""
        with get_connection() as conn:
            # Insere o depósito
            conn.execute(
                text("""
                    INSERT INTO DEPOSITO_SAQUE 
                    (carteira_id, moeda_id, tipo_movimentacao, valor, taxa, valor_liquido)
                    VALUES (:carteira_id, :moeda_id, 'DEPOSITO', :valor, 0, :valor)
                """),
                {
                    "carteira_id": carteira_id,
                    "moeda_id": id_moeda,
                    "valor": valor,
                },
            )

            # Retorna os dados da transação
            row = conn.execute(
                text("""
                    SELECT id, carteira_id, moeda_id, tipo_movimentacao, valor, taxa, valor_liquido, data_movimentacao
                    FROM DEPOSITO_SAQUE
                    WHERE carteira_id = :carteira_id
                    ORDER BY data_movimentacao DESC
                    LIMIT 1
                """),
                {"carteira_id": carteira_id},
            ).mappings().first()

            return dict(row) if row else {}

    def registrar_saque(
        self, 
        carteira_id: int,
        id_moeda: int, 
        valor: float,
        taxa: float = 0.01  # 1% de taxa
    ) -> Dict[str, Any]:
        """Registra um saque (com taxa)"""
        valor_taxa = valor * taxa
        valor_liquido = valor + valor_taxa

        with get_connection() as conn:
            # Insere o saque
            conn.execute(
                text("""
                    INSERT INTO DEPOSITO_SAQUE 
                    (carteira_id, moeda_id, tipo_movimentacao, valor, taxa, valor_liquido)
                    VALUES (:carteira_id, :moeda_id, 'SAQUE', :valor, :taxa_valor, :valor_liquido)
                """),
                {
                    "carteira_id": carteira_id,
                    "moeda_id": id_moeda,
                    "valor": valor,
                    "taxa_valor": valor_taxa,
                    "valor_liquido": valor_liquido,
                },
            )

            # Retorna os dados da transação
            row = conn.execute(
                text("""
                    SELECT id, carteira_id, moeda_id, tipo_movimentacao, valor, taxa, valor_liquido, data_movimentacao
                    FROM DEPOSITO_SAQUE
                    WHERE carteira_id = :carteira_id
                    ORDER BY data_movimentacao DESC
                    LIMIT 1
                """),
                {"carteira_id": carteira_id},
            ).mappings().first()

            return dict(row) if row else {}

    def obter_historico(self, carteira_id: int, limite: int = 10) -> List[Dict[str, Any]]:
        """Obtém histórico de depósitos e saques"""
        with get_connection() as conn:
            rows = conn.execute(
                text("""
                    SELECT id, carteira_id, moeda_id, tipo_movimentacao, valor, taxa, valor_liquido, data_movimentacao
                    FROM DEPOSITO_SAQUE
                    WHERE carteira_id = :carteira_id
                    ORDER BY data_movimentacao DESC
                    LIMIT :limite
                """),
                {"carteira_id": carteira_id, "limite": limite},
            ).mappings().fetchall()

            return [dict(row) for row in rows]


class ConversaoRepository:
    """Acesso a dados de conversões entre moedas"""

    def registrar_conversao(
        self,
        carteira_id: int,
        id_moeda_origem: int,
        id_moeda_destino: int,
        valor_origem: float,
        cotacao: float,
        taxa: float = 0.02  # 2% de taxa
    ) -> Dict[str, Any]:
        """Registra uma conversão entre moedas"""
        taxa_valor = valor_origem * cotacao * taxa
        valor_destino_liquido = (valor_origem * cotacao) - taxa_valor

        with get_connection() as conn:
            # Insere a conversão
            conn.execute(
                text("""
                    INSERT INTO CONVERSAO 
                    (carteira_id, moeda_origem_id, moeda_destino_id, 
                     valor_origem, taxa_conversao, valor_destino_liquido, cotacao_utilizada)
                    VALUES (:carteira_id, :id_origem, :id_destino, :valor_origem, 
                            :taxa, :valor_destino, :cotacao)
                """),
                {
                    "carteira_id": carteira_id,
                    "id_origem": id_moeda_origem,
                    "id_destino": id_moeda_destino,
                    "valor_origem": valor_origem,
                    "taxa": taxa_valor,
                    "valor_destino": valor_destino_liquido,
                    "cotacao": cotacao,
                },
            )

            # Retorna os dados da conversão
            row = conn.execute(
                text("""
                    SELECT id, carteira_id, moeda_origem_id, moeda_destino_id,
                           valor_origem, taxa_conversao, valor_destino_liquido,
                           cotacao_utilizada, data_conversao
                    FROM CONVERSAO
                    WHERE carteira_id = :carteira_id
                    ORDER BY data_conversao DESC
                    LIMIT 1
                """),
                {"carteira_id": carteira_id},
            ).mappings().first()

            return dict(row) if row else {}

    def obter_historico(self, carteira_id: int, limite: int = 10) -> List[Dict[str, Any]]:
        """Obtém histórico de conversões"""
        with get_connection() as conn:
            rows = conn.execute(
                text("""
                    SELECT id, carteira_id, moeda_origem_id, moeda_destino_id,
                           valor_origem, taxa_conversao, valor_destino_liquido,
                           cotacao_utilizada, data_conversao
                    FROM CONVERSAO
                    WHERE carteira_id = :carteira_id
                    ORDER BY data_conversao DESC
                    LIMIT :limite
                """),
                {"carteira_id": carteira_id, "limite": limite},
            ).mappings().fetchall()

            return [dict(row) for row in rows]


class TransferenciaRepository:
    """Acesso a dados de transferências entre carteiras"""

    def registrar_transferencia(
        self,
        carteira_origem_id: int,
        carteira_destino_id: int,
        id_moeda: int,
        valor: float,
        taxa: float = 0.005  # 0.5% de taxa
    ) -> Dict[str, Any]:
        """Registra uma transferência entre carteiras"""
        taxa_valor = valor * taxa
        valor_liquido_destino = valor  # Destino recebe sem taxa

        with get_connection() as conn:
            # Insere a transferência
            conn.execute(
                text("""
                    INSERT INTO TRANSFERENCIA 
                    (carteira_origem_id, carteira_destino_id, moeda_id, 
                     valor_transferido, taxa_transferencia, valor_liquido_destino)
                    VALUES (:carteira_orig, :carteira_dest, :moeda_id, 
                            :valor, :taxa, :valor_liquido)
                """),
                {
                    "carteira_orig": carteira_origem_id,
                    "carteira_dest": carteira_destino_id,
                    "moeda_id": id_moeda,
                    "valor": valor,
                    "taxa": taxa_valor,
                    "valor_liquido": valor_liquido_destino,
                },
            )

            # Retorna os dados da transferência
            row = conn.execute(
                text("""
                    SELECT id, carteira_origem_id, carteira_destino_id, moeda_id,
                           valor_transferido, taxa_transferencia, valor_liquido_destino,
                           data_transferencia
                    FROM TRANSFERENCIA
                    WHERE carteira_origem_id = :carteira_orig
                    ORDER BY data_transferencia DESC
                    LIMIT 1
                """),
                {"carteira_orig": carteira_origem_id},
            ).mappings().first()

            return dict(row) if row else {}

    def obter_historico_enviado(self, carteira_id: int, limite: int = 10) -> List[Dict[str, Any]]:
        """Obtém histórico de transferências enviadas"""
        with get_connection() as conn:
            rows = conn.execute(
                text("""
                    SELECT id, carteira_origem_id, carteira_destino_id, moeda_id,
                           valor_transferido, taxa_transferencia, valor_liquido_destino,
                           data_transferencia
                    FROM TRANSFERENCIA
                    WHERE carteira_origem_id = :carteira_id
                    ORDER BY data_transferencia DESC
                    LIMIT :limite
                """),
                {"carteira_id": carteira_id, "limite": limite},
            ).mappings().fetchall()

            return [dict(row) for row in rows]

    def obter_historico_recebido(self, carteira_id: int, limite: int = 10) -> List[Dict[str, Any]]:
        """Obtém histórico de transferências recebidas"""
        with get_connection() as conn:
            rows = conn.execute(
                text("""
                    SELECT id, carteira_origem_id, carteira_destino_id, moeda_id,
                           valor_transferido, taxa_transferencia, valor_liquido_destino,
                           data_transferencia
                    FROM TRANSFERENCIA
                    WHERE carteira_destino_id = :carteira_id
                    ORDER BY data_transferencia DESC
                    LIMIT :limite
                """),
                {"carteira_id": carteira_id, "limite": limite},
            ).mappings().fetchall()

            return [dict(row) for row in rows]
