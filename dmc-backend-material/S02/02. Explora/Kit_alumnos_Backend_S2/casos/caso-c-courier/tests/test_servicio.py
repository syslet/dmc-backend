from datetime import datetime

import pytest

from app.domain.envio import Destinatario, Envio, EnvioNoEncontradoError, Evento
from app.repositories.envio_repository import EnvioRepositoryEnMemoria
from app.services.rastreo_service import RastreoService


def _evento(texto: str, estado: str) -> Evento:
    return Evento(fecha_hora=datetime.fromisoformat(texto), estado=estado, lugar="Lima")


def test_dias_en_transito_cuenta_dias_calendario():
    """RN-C1.3 Días calendario aunque no pasen 24 horas."""
    envio = Envio(
        codigo="RE-000001",
        origen="Lima",
        destino="Lima",
        destinatario=Destinatario(nombre="Ana Pérez", documento="12345678"),
        eventos=[
            _evento("2026-12-10T23:00:00", "REGISTRADO"),
            _evento("2026-12-11T01:00:00", "ENTREGADO"),
        ],
    )
    rastreo = RastreoService(EnvioRepositoryEnMemoria([envio])).rastrear("RE-000001")
    assert rastreo.dias_en_transito == 1


def test_error_de_dominio():
    """CA-C1.3 El servicio lanza un error de dominio."""
    with pytest.raises(EnvioNoEncontradoError):
        RastreoService(EnvioRepositoryEnMemoria([])).rastrear("RE-999999")
