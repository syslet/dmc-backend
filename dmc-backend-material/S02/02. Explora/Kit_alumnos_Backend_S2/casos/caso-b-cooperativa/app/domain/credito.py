from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, Field, PlainSerializer


def _formato(decimales: int):
    return PlainSerializer(lambda valor: f"{valor:.{decimales}f}", return_type=str)


Soles = Annotated[Decimal, _formato(2)]
Porcentaje4 = Annotated[Decimal, _formato(4)]


class ProductoCredito(BaseModel):
    codigo: str
    nombre: str
    tea: Decimal
    monto_min: Decimal
    monto_max: Decimal
    plazo_min: int
    plazo_max: int


class SolicitudSimulacion(BaseModel):
    producto: str
    monto: Decimal = Field(gt=0)
    plazo_meses: int = Field(gt=0)


class Simulacion(BaseModel):
    producto: str
    monto: Soles
    plazo_meses: int
    tea: Soles
    tem: Porcentaje4
    cuota: Soles
    seguro_mensual: Soles
    cuota_total: Soles
    total_pagar: Soles
    total_intereses: Soles


class ProductoNoEncontradoError(Exception):
    def __init__(self, codigo: str) -> None:
        super().__init__(f"Producto de crédito {codigo} no encontrado")


class FueraDeRangoError(Exception):
    """El monto o el plazo no cumplen el rango del producto (RN-B1.4)."""
