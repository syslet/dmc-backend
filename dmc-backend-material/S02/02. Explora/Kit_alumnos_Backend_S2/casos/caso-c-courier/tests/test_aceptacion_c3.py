"""Pruebas de aceptación del cambio de alcance G3 (caso C)."""


def test_ca_c3_1_destinatario_protegido(cliente):
    """CA-C3.1 Destinatario protegido."""
    cuerpo = cliente.get("/api/v1/envios/RE-104233").json()
    assert cuerpo["destinatario"] == {"nombre": "Lucía M.", "documento": "*****912"}


def test_ca_c3_2_ruc(cliente):
    """CA-C3.2 Documento de 11 dígitos (RUC)."""
    cuerpo = cliente.get("/api/v1/envios/RE-104261").json()
    assert cuerpo["destinatario"]["documento"] == "********567"
