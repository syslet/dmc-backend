from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status

from app.api.dependencias import obtener_rastreo_service
from app.domain.envio import PATRON_CODIGO, EnvioNoEncontradoError, Rastreo
from app.services.rastreo_service import RastreoService

router = APIRouter(prefix="/envios", tags=["rastreo"])


@router.get("/{codigo}", response_model=Rastreo)
def rastrear(
    servicio: Annotated[RastreoService, Depends(obtener_rastreo_service)],
    codigo: Annotated[str, Path(pattern=PATRON_CODIGO)],
) -> Rastreo:
    try:
        return servicio.rastrear(codigo)
    except EnvioNoEncontradoError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
