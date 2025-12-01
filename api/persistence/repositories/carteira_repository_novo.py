import os
import secrets
import hashlib
from typing import Dict, Any, Optional, List
from datetime import datetime

from sqlalchemy import text

from api.persistence.db import get_connection


class CarteiraRepository:
    """Acesso a dados da carteira usando SQL puro com novo schema"""

    def criar(self) -> Dict[str, Any]:
        """
        Gera chave pública, chave privada, salva no banco (apenas hash da privada)
        e retorna os dados da carteira + chave privada em claro.
        """
        # Geração das chaves
        chave_privada = secrets.token_hex(32)  # 64 caracteres hex
        endereco_publico = secrets.token_hex(20)  # "chave pública" simplificada
        hash_chave_privada = hashlib.sha256(chave_privada.encode()).hexdigest()

        with get_connection() as conn:
            # INSERT na tabela CARTEIRA
            conn.execute(
                text("""
                    INSERT INTO CARTEIRA (endereco_publico, hash_chave_privada, status)
                    VALUES (:endereco, :hash, 'ATIVA')
                """),
                {"endereco": endereco_publico, "hash": hash_chave_privada},
            )

            # Retornar a carteira criada
            row = conn.execute(
                text("""
                    SELECT id, endereco_publico, data_criacao, status, hash_chave_privada
                    FROM CARTEIRA
                    WHERE endereco_publico = :endereco
                """),
                {"endereco": endereco_publico},
            ).mappings().first()

            if not row:
                raise Exception("Falha ao criar carteira")

            carteira_id = row["id"]

            # Criar saldos zerados para todas as moedas
            moedas = conn.execute(text("SELECT id FROM MOEDA")).fetchall()
            for (moeda_id,) in moedas:
                conn.execute(
                    text("""
                        INSERT INTO SALDO_CARTEIRA (carteira_id, moeda_id, saldo)
                        VALUES (:carteira_id, :moeda_id, 0)
                    """),
                    {"carteira_id": carteira_id, "moeda_id": moeda_id},
                )

            return {
                "endereco_publico": row["endereco_publico"],
                "chave_privada": chave_privada,  # Retorna em claro apenas aqui
                "data_criacao": row["data_criacao"],
                "status": row["status"],
            }

    def obter_por_endereco(self, endereco_publico: str) -> Optional[Dict[str, Any]]:
        """Obtém informações de uma carteira"""
        with get_connection() as conn:
            row = conn.execute(
                text("""
                    SELECT id, endereco_publico, data_criacao, status, hash_chave_privada
                    FROM CARTEIRA
                    WHERE endereco_publico = :endereco
                """),
                {"endereco": endereco_publico},
            ).mappings().first()

            return dict(row) if row else None

    def validar_chave_privada(self, endereco_publico: str, chave_privada: str) -> bool:
        """Valida se a chave privada está correta (comparando hash)"""
        hash_fornecido = hashlib.sha256(chave_privada.encode()).hexdigest()

        with get_connection() as conn:
            row = conn.execute(
                text("""
                    SELECT hash_chave_privada
                    FROM CARTEIRA
                    WHERE endereco_publico = :endereco
                """),
                {"endereco": endereco_publico},
            ).mappings().first()

            if not row:
                return False

            return row["hash_chave_privada"] == hash_fornecido

    def listar_saldos(self, endereco_publico: str) -> List[Dict[str, Any]]:
        """Lista todos os saldos de uma carteira"""
        with get_connection() as conn:
            rows = conn.execute(
                text("""
                    SELECT c.endereco_publico, m.id as id_moeda, m.sigla, 
                           sc.saldo, sc.data_atualizacao
                    FROM SALDO_CARTEIRA sc
                    JOIN CARTEIRA c ON sc.carteira_id = c.id
                    JOIN MOEDA m ON sc.moeda_id = m.id
                    WHERE c.endereco_publico = :endereco
                """),
                {"endereco": endereco_publico},
            ).mappings().fetchall()

            return [dict(row) for row in rows]

    def obter_saldo(self, endereco_publico: str, id_moeda: int) -> Optional[Dict[str, Any]]:
        """Obtém o saldo de uma moeda específica"""
        with get_connection() as conn:
            row = conn.execute(
                text("""
                    SELECT c.endereco_publico, m.id as id_moeda, m.sigla, 
                           sc.saldo, sc.data_atualizacao
                    FROM SALDO_CARTEIRA sc
                    JOIN CARTEIRA c ON sc.carteira_id = c.id
                    JOIN MOEDA m ON sc.moeda_id = m.id
                    WHERE c.endereco_publico = :endereco AND m.id = :id_moeda
                """),
                {"endereco": endereco_publico, "id_moeda": id_moeda},
            ).mappings().first()

            return dict(row) if row else None

    def atualizar_saldo(self, endereco_publico: str, id_moeda: int, novo_saldo: float) -> bool:
        """Atualiza o saldo de uma moeda"""
        with get_connection() as conn:
            # Obter ID da carteira primeiro
            carteira = conn.execute(
                text("SELECT id FROM CARTEIRA WHERE endereco_publico = :endereco"),
                {"endereco": endereco_publico},
            ).fetchone()

            if not carteira:
                raise ValueError("Carteira não encontrada")

            carteira_id = carteira[0]

            conn.execute(
                text("""
                    UPDATE SALDO_CARTEIRA
                    SET saldo = :saldo
                    WHERE carteira_id = :carteira_id AND moeda_id = :id_moeda
                """),
                {"saldo": novo_saldo, "carteira_id": carteira_id, "id_moeda": id_moeda},
            )
        return True

    def obter_id_carteira(self, endereco_publico: str) -> Optional[int]:
        """Obtém o ID da carteira pelo endereço público"""
        with get_connection() as conn:
            row = conn.execute(
                text("SELECT id FROM CARTEIRA WHERE endereco_publico = :endereco"),
                {"endereco": endereco_publico},
            ).fetchone()

            return row[0] if row else None


class MoedaRepository:
    """Acesso a dados de moedas"""

    def listar_todas(self) -> List[Dict[str, Any]]:
        """Lista todas as moedas"""
        with get_connection() as conn:
            rows = conn.execute(
                text("SELECT id, sigla, nome FROM MOEDA")
            ).mappings().fetchall()

            return [dict(row) for row in rows]

    def obter_por_id(self, id_moeda: int) -> Optional[Dict[str, Any]]:
        """Obtém uma moeda por ID"""
        with get_connection() as conn:
            row = conn.execute(
                text("SELECT id, sigla, nome FROM MOEDA WHERE id = :id"),
                {"id": id_moeda},
            ).mappings().first()

            return dict(row) if row else None

    def obter_por_sigla(self, sigla: str) -> Optional[Dict[str, Any]]:
        """Obtém uma moeda por sigla"""
        with get_connection() as conn:
            row = conn.execute(
                text("SELECT id, sigla, nome FROM MOEDA WHERE sigla = :sigla"),
                {"sigla": sigla.upper()},
            ).mappings().first()

            return dict(row) if row else None
