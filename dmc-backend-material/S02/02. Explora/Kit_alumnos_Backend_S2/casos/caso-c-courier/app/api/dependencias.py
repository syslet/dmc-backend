from functools import lru_cache

from app.core.config import configuracion
from app.repositories.envio_repository import EnvioRepository, EnvioRepositoryEnMemoria
from app.services.rastreo_service import RastreoService


@lru_cache
def obtener_repositorio() -> EnvioRepository:
    return EnvioRepositoryEnMemoria.desde_json(configuracion.carpeta_datos / "envios.json")


def obtener_rastreo_service() -> RastreoService:
    return RastreoService(obtener_repositorio())
