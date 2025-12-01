from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routers import (
    carteira_router,
    deposito_router,
    saque_router,
    conversao_router,
    transferencia_router,
)

app = FastAPI(
    title="Carteira Digital API",
    description="API para gerenciar carteiras digitais e transações",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(carteira_router.router)
app.include_router(deposito_router.router)
app.include_router(saque_router.router)
app.include_router(conversao_router.router)
app.include_router(transferencia_router.router)


@app.get("/", tags=["Health"])
def root():
    """Health check da API"""
    return {"message": "Carteira Digital API está rodando! 🚀"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)