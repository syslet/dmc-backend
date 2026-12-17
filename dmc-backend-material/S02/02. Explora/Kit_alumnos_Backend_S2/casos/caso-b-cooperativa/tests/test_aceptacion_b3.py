"""Pruebas de aceptación del cambio de alcance G3 (caso B)."""


def test_ca_b3_1_con_seguro(cliente):
    """CA-B3.1 Simulación con seguro."""
    cuerpo = cliente.post(
        "/api/v1/simulaciones",
        json={"producto": "CONSUMO", "monto": "10000.00", "plazo_meses": 12},
    ).json()
    assert cuerpo["cuota"] == "910.46"
    assert cuerpo["seguro_mensual"] == "6.00"
    assert cuerpo["cuota_total"] == "916.46"
    assert cuerpo["total_pagar"] == "10997.52"
    assert cuerpo["total_intereses"] == "925.52"
