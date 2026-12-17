from functools import lru_cache

from app.core.config import configuracion
from app.repositories.agenda_repository import AgendaRepository, AgendaRepositoryEnMemoria
from app.services.horarios_service import HorariosService


@lru_cache
def obtener_repositorio() -> AgendaRepository:
    return AgendaRepositoryEnMemoria.desde_json(configuracion.carpeta_datos)


def obtener_horarios_service() -> HorariosService:
    return HorariosService(obtener_repositorio())
