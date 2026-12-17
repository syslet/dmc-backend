"""Pruebas de aceptación del cambio de alcance G3 (caso A)."""

URL = "/api/v1/medicos/{}/horarios"


def test_ca_a3_1_sabado(cliente):
    """CA-A3.1 Sábado con una cita."""
    respuesta = cliente.get(URL.format("MED-002"), params={"fecha": "2026-12-19"})
    assert respuesta.json()["horarios"] == ["08:00", "09:00", "09:30"]


def test_ca_a3_2_domingo(cliente):
    """CA-A3.2 Domingo."""
    respuesta = cliente.get(URL.format("MED-001"), params={"fecha": "2026-12-20"})
    assert respuesta.json()["horarios"] == []
