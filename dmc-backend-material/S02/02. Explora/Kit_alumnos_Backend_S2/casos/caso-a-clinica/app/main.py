from fastapi import FastAPI

from app.api.routers import health, medicos
from app.core.config import configuracion


def crear_app() -> FastAPI:
    app = FastAPI(title="Clínica San Gabriel · citas-api", version=configuracion.version)
    app.include_router(health.router, prefix=configuracion.prefijo_api)
    app.include_router(medicos.router, prefix=configuracion.prefijo_api)
    return app


app = crear_app()
