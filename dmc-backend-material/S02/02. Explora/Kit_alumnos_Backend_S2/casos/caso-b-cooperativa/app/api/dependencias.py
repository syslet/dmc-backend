from functools import lru_cache

from app.core.config import configuracion
from app.repositories.producto_credito_repository import (
    ProductoCreditoRepository,
    ProductoCreditoRepositoryEnMemoria,
)
from app.services.simulador_service import SimuladorService


@lru_cache
def obtener_repositorio() -> ProductoCreditoRepository:
    return ProductoCreditoRepositoryEnMemoria.desde_json(
        configuracion.carpeta_datos / "productos_credito.json"
    )


def obtener_simulador_service() -> SimuladorService:
    return SimuladorService(obtener_repositorio())
