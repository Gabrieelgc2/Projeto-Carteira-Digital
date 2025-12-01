#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para executar a API Carteira Digital com Uvicorn
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Carregar variáveis de ambiente
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

# Importar FastAPI app
from api.main import app

if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", "8000"))
    
    print(f"🚀 Iniciando Carteira Digital API")
    print(f"   Host: {host}")
    print(f"   Port: {port}")
    print(f"   Acesse: http://localhost:{port}/docs")
    
    uvicorn.run(
        "api.main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
