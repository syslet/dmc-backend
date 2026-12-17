"""Pruebas de aceptación de la HU-B1 (se comparten al cerrar el ejercicio G2)."""

URL = "/api/v1/simulaciones"


def _simular(cliente, producto, monto, plazo):
    return cliente.post(URL, json={"producto": producto, "monto": monto, "plazo_meses": plazo})


def test_ca_b1_1_consumo(cliente):
    """CA-B1.1 Simulación de consumo."""
    respuesta = _simular(cliente, "CONSUMO", "10000.00", 12)
    assert respuesta.status_code == 201
    cuerpo = respuesta.json()
    assert cuerpo["tem"] == "1.3888"
    assert cuerpo["cuota"] == "910.46"
    assert cuerpo["total_pagar"] == "10997.52"
    assert cuerpo["total_intereses"] == "925.52"


def test_ca_b1_2_vehicular(cliente):
    """CA-B1.2 Simulación vehicular."""
    cuerpo = _simular(cliente, "VEHICULAR", "45000.00", 48).json()
    assert cuerpo["cuota"] == "1181.41"
    assert cuerpo["total_intereses"] == "11707.68"


def test_ca_b1_3_monto_fuera_de_rango(cliente):
    """CA-B1.3 Monto fuera de rango."""
    respuesta = _simular(cliente, "CONSUMO", "300.00", 12)
    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "Monto fuera de rango para CONSUMO: 500.00 a 30000.00"


def test_ca_b1_4_plazo_fuera_de_rango(cliente):
    """CA-B1.4 Plazo fuera de rango."""
    respuesta = _simular(cliente, "CONSUMO", "10000.00", 40)
    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "Plazo fuera de rango para CONSUMO: 6 a 36 meses"


def test_ca_b1_5_producto_inexistente(cliente):
    """CA-B1.5 Producto inexistente."""
    respuesta = _simular(cliente, "LEASING", "10000.00", 12)
    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "Producto de crédito LEASING no encontrado"}
