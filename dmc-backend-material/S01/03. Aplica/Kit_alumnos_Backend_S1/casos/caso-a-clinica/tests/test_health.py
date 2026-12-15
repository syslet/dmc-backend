def test_health(cliente):
    """El servicio responde su estado."""
    respuesta = cliente.get("/api/v1/health")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"
