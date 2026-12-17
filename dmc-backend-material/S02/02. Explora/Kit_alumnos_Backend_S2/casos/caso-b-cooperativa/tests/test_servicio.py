from decimal import Decimal

import pytest

from app.domain.credito import FueraDeRangoError, ProductoCredito, SolicitudSimulacion
from app.repositories.producto_credito_repository import ProductoCreditoRepositoryEnMemoria
from app.services.simulador_service import SimuladorService

PRODUCTO = ProductoCredito(
    codigo="PRUEBA",
    nombre="Prueba",
    tea=Decimal("24.00"),
    monto_min=Decimal("1000"),
    monto_max=Decimal("50000"),
    plazo_min=6,
    plazo_max=24,
)
SERVICIO = SimuladorService(ProductoCreditoRepositoryEnMemoria([PRODUCTO]))


def test_cuota_con_decimal():
    """RN-B1.2 La cuota se redondea a 2 decimales con Decimal."""
    simulacion = SERVICIO.simular(
        SolicitudSimulacion(producto="PRUEBA", monto=Decimal("5000"), plazo_meses=6)
    )
    assert simulacion.cuota == Decimal("886.88")


def test_limites_del_rango_son_validos():
    """RN-B1.4 Los extremos del rango están permitidos."""
    simulacion = SERVICIO.simular(
        SolicitudSimulacion(producto="PRUEBA", monto=Decimal("1000"), plazo_meses=24)
    )
    assert simulacion.plazo_meses == 24


def test_fuera_de_rango_es_error_de_dominio():
    """CA-B1.3 El servicio lanza un error de dominio."""
    with pytest.raises(FueraDeRangoError):
        SERVICIO.simular(
            SolicitudSimulacion(producto="PRUEBA", monto=Decimal("999"), plazo_meses=12)
        )
