from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencias import obtener_simulador_service
from app.domain.credito import (
    FueraDeRangoError,
    ProductoNoEncontradoError,
    Simulacion,
    SolicitudSimulacion,
)
from app.services.simulador_service import SimuladorService

router = APIRouter(prefix="/simulaciones", tags=["simulaciones"])


@router.post("", response_model=Simulacion, status_code=status.HTTP_201_CREATED)
def simular(
    solicitud: SolicitudSimulacion,
    servicio: Annotated[SimuladorService, Depends(obtener_simulador_service)],
) -> Simulacion:
    try:
        return servicio.simular(solicitud)
    except ProductoNoEncontradoError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    except FueraDeRangoError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
