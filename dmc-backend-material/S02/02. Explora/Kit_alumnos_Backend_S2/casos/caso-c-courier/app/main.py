from fastapi import FastAPI

from app.api.routers import envios, health
from app.core.config import configuracion


def crear_app() -> FastAPI:
    app = FastAPI(title="RutaExpress · rastreo-api", version=configuracion.version)
    app.include_router(health.router, prefix=configuracion.prefijo_api)
    app.include_router(envios.router, prefix=configuracion.prefijo_api)
    return app


app = crear_app()
