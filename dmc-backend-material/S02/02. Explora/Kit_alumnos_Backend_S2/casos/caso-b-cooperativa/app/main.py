from fastapi import FastAPI

from app.api.routers import health, simulaciones
from app.core.config import configuracion


def crear_app() -> FastAPI:
    app = FastAPI(title="Cooperativa Ahorro Andino · creditos-api", version=configuracion.version)
    app.include_router(health.router, prefix=configuracion.prefijo_api)
    app.include_router(simulaciones.router, prefix=configuracion.prefijo_api)
    return app


app = crear_app()
