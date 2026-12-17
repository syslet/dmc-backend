"""Pruebas de aceptación de la HU-C1 (se comparten al cerrar el ejercicio G2)."""

import pytest


def test_ca_c1_1_envio_en_reparto(cliente):
    """CA-C1.1 Envío en reparto."""
    respuesta = cliente.get("/api/v1/envios/RE-104233")
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["estado_actual"] == "EN_REPARTO"
    assert cuerpo["dias_en_transito"] == 3
    fechas = [e["fecha_hora"] for e in cuerpo["eventos"]]
    assert len(fechas) == 4
    assert fechas == sorted(fechas)


def test_ca_c1_2_envio_entregado(cliente):
    """CA-C1.2 Envío entregado."""
    cuerpo = cliente.get("/api/v1/envios/RE-104250").json()
    assert cuerpo["estado_actual"] == "ENTREGADO"
    assert cuerpo["eventos"][-1]["lugar"] == "Trujillo"


def test_ca_c1_3_envio_inexistente(cliente):
    """CA-C1.3 Envío inexistente."""
    respuesta = cliente.get("/api/v1/envios/RE-999999")
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Envío RE-999999 no encontrado"}


@pytest.mark.parametrize("codigo", ["RE-12", "re-104233"])
def test_ca_c1_4_codigo_invalido(cliente, codigo):
    """CA-C1.4 Código inválido."""
    assert cliente.get(f"/api/v1/envios/{codigo}").status_code == 422
