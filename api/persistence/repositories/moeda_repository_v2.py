from typing import Dict, Any, List
from datetime import datetime
from sqlalchemy import text
from api.persistence.db import get_connection


class MoedaRepository:
    """Acesso a dados de moedas - com fallback para diferentes estruturas de coluna"""

    def _get_id_column_name(self, conn):
        """Detecta o nome da coluna de ID automaticamente"""
        try:
            conn.execute(text("SELECT id_moeda FROM MOEDA LIMIT 1"))
            return "id_moeda"
        except:
            try:
                conn.execute(text("SELECT id FROM MOEDA LIMIT 1"))
                return "id"
            except:
                raise ValueError("Não foi possível detectar a coluna de ID em MOEDA")

    def criar(self, sigla: str, nome: str) -> Dict[str, Any]:
        """Cria uma nova moeda no banco"""
        with get_connection() as conn:
            id_col = self._get_id_column_name(conn)
            
            # Verificar se moeda já existe
            existing = conn.execute(
                text(f"SELECT {id_col} FROM MOEDA WHERE sigla = :sigla"),
                {"sigla": sigla}
            ).mappings().first()
            
            if existing:
                raise ValueError(f"Moeda com sigla '{sigla}' já existe")
            
            # Inserir nova moeda
            try:
                conn.execute(
                    text("""
                        INSERT INTO MOEDA (sigla, nome, data_criacao)
                        VALUES (:sigla, :nome, NOW())
                    """),
                    {"sigla": sigla, "nome": nome}
                )
            except:
                conn.execute(
                    text("""
                        INSERT INTO MOEDA (sigla, nome)
                        VALUES (:sigla, :nome)
                    """),
                    {"sigla": sigla, "nome": nome}
                )
            
            # Retornar a moeda criada
            row = conn.execute(
                text(f"""
                    SELECT {id_col} as id_moeda, sigla, nome
                    FROM MOEDA
                    WHERE sigla = :sigla
                """),
                {"sigla": sigla}
            ).mappings().first()
            
            if not row:
                raise Exception("Falha ao criar moeda")
            
            return {
                "id_moeda": row["id_moeda"],
                "sigla": row["sigla"],
                "nome": row["nome"],
                "data_criacao": datetime.now()
            }

    def listar_todas(self) -> List[Dict[str, Any]]:
        """Lista todas as moedas"""
        with get_connection() as conn:
            id_col = self._get_id_column_name(conn)
            
            rows = conn.execute(
                text(f"SELECT {id_col} as id_moeda, sigla, nome FROM MOEDA ORDER BY {id_col}")
            ).mappings().fetchall()
            
            return [dict(row) for row in rows]

    def obter_por_id(self, id_moeda: int) -> Dict[str, Any]:
        """Obtém uma moeda por ID"""
        with get_connection() as conn:
            id_col = self._get_id_column_name(conn)
            
            row = conn.execute(
                text(f"SELECT {id_col} as id_moeda, sigla, nome FROM MOEDA WHERE {id_col} = :id"),
                {"id": id_moeda}
            ).mappings().first()
            
            if not row:
                raise ValueError(f"Moeda com ID {id_moeda} não encontrada")
            
            return dict(row)

    def obter_por_sigla(self, sigla: str) -> Dict[str, Any]:
        """Obtém uma moeda por sigla"""
        with get_connection() as conn:
            id_col = self._get_id_column_name(conn)
            
            row = conn.execute(
                text(f"SELECT {id_col} as id_moeda, sigla, nome FROM MOEDA WHERE sigla = :sigla"),
                {"sigla": sigla}
            ).mappings().first()
            
            if not row:
                raise ValueError(f"Moeda com sigla '{sigla}' não encontrada")
            
            return dict(row)
