from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query, status

from app.api.dependencias import obtener_horarios_service
from app.domain.agenda import PATRON_MEDICO, Disponibilidad, MedicoNoEncontradoError
from app.services.horarios_service import HorariosService

router = APIRouter(prefix="/medicos", tags=["horarios"])


@router.get("/{codigo}/horarios", response_model=Disponibilidad)
def horarios_disponibles(
    servicio: Annotated[HorariosService, Depends(obtener_horarios_service)],
    codigo: Annotated[str, Path(pattern=PATRON_MEDICO)],
    fecha: Annotated[date, Query()],
) -> Disponibilidad:
    try:
        return servicio.disponibles(codigo, fecha)
    except MedicoNoEncontradoError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
