"""Pruebas de aceptación de la HU-A1 (se comparten al cerrar el ejercicio G2)."""

import pytest

URL = "/api/v1/medicos/{}/horarios"


def test_ca_a1_1_medico_con_citas(cliente):
    """CA-A1.1 Médico con citas ese día."""
    respuesta = cliente.get(URL.format("MED-001"), params={"fecha": "2026-12-15"})
    assert respuesta.status_code == 200
    assert respuesta.json()["horarios"] == ["08:30", "09:00", "10:00", "10:30", "11:00", "11:30"]


def test_ca_a1_2_medico_sin_citas(cliente):
    """CA-A1.2 Médico sin citas ese día."""
    horarios = cliente.get(URL.format("MED-003"), params={"fecha": "2026-12-15"}).json()["horarios"]
    assert horarios[0] == "08:00"
    assert horarios[-1] == "11:30"
    assert len(horarios) == 8


def test_ca_a1_4_medico_inexistente(cliente):
    """CA-A1.4 Médico inexistente."""
    respuesta = cliente.get(URL.format("MED-999"), params={"fecha": "2026-12-15"})
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Médico MED-999 no encontrado"}


@pytest.mark.parametrize(("codigo", "fecha"), [("med-1", "2026-12-15"), ("MED-001", "15-12-2026")])
def test_ca_a1_5_entrada_invalida(cliente, codigo, fecha):
    """CA-A1.5 Entrada inválida."""
    assert cliente.get(URL.format(codigo), params={"fecha": fecha}).status_code == 422
