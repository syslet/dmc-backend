from fastapi import APIRouter
from pydantic import BaseModel

from app.core.config import configuracion

router = APIRouter(tags=["salud"])


class EstadoServicio(BaseModel):
    estado: str
    servicio: str
    version: str


@router.get("/health", response_model=EstadoServicio)
def health() -> EstadoServicio:
    return EstadoServicio(
        estado="ok", servicio=configuracion.nombre_servicio, version=configuracion.version
    )
