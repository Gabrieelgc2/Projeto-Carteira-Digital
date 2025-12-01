from api.persistence.repositories.moeda_repository_v2 import MoedaRepository


class MoedaService:
    """Serviço para operações com moedas"""
    
    def __init__(self):
        self.repo = MoedaRepository()
    
    def criar_moeda(self, sigla: str, nome: str):
        """Cria uma nova moeda"""
        if not sigla or not nome:
            raise ValueError("Sigla e nome são obrigatórios")
        
        if len(sigla) > 10:
            raise ValueError("Sigla não pode ter mais de 10 caracteres")
        
        if len(nome) > 100:
            raise ValueError("Nome não pode ter mais de 100 caracteres")
        
        return self.repo.criar(sigla.upper(), nome)
    
    def listar_moedas(self):
        """Lista todas as moedas"""
        return self.repo.listar_todas()
    
    def obter_moeda(self, id_moeda: int):
        """Obtém uma moeda por ID"""
        return self.repo.obter_por_id(id_moeda)
    
    def obter_moeda_por_sigla(self, sigla: str):
        """Obtém uma moeda por sigla"""
        return self.repo.obter_por_sigla(sigla.upper())
