from datetime import date

import pytest

from app.domain.agenda import Cita, Medico, MedicoNoEncontradoError
from app.repositories.agenda_repository import AgendaRepositoryEnMemoria
from app.services.horarios_service import HorariosService


def _servicio(*citas: Cita) -> HorariosService:
    medico = Medico(codigo="MED-100", nombre="Dr. Prueba", especialidad="general")
    return HorariosService(AgendaRepositoryEnMemoria([medico], list(citas)))


def test_cita_anulada_libera_bloque():
    """RN-A1.2 Una cita anulada libera el bloque."""
    cita = Cita(
        medico="MED-100", fecha=date(2026, 12, 15), hora="08:00", paciente="P", estado="anulada"
    )
    assert "08:00" in _servicio(cita).disponibles("MED-100", date(2026, 12, 15)).horarios


def test_error_de_dominio():
    """CA-A1.4 El servicio lanza un error de dominio."""
    with pytest.raises(MedicoNoEncontradoError):
        _servicio().disponibles("MED-999", date(2026, 12, 15))
