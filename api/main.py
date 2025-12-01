from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(
        title="Carteira Digital API",
        version="1.0.0",
        description="API educacional de carteira digital com SQL puro e FastAPI.",
    )

    @app.get("/", tags=["Health"])
    def hello_world():
        """Endpoint de teste - Hello World"""
        return {
            "message": "Hello World - Carteira Digital API",
            "status": "running",
            "version": "1.0.0"
        }

    # Importar routers
    try:
        from api.routers.all_routers_novo import router as all_routers
        app.include_router(all_routers)
    except Exception as e:
        print(f"⚠️  Aviso: Não foi possível carregar routers: {e}")

    return app


app = create_app()



