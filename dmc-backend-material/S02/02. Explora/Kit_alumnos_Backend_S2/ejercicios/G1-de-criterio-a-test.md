# G1 · De criterio a test (en grupo, sin IA)

Usen `distriandes/specs/03-historias-sesion2.md`, la HU-04 (reservar stock).

## Parte A · Del Gherkin al test

Para el criterio **CA-04.2 Stock insuficiente**, completen en una hoja o en el chat de la sala:

| Parte del test | Qué va |
|---|---|
| Nombre del test | |
| Docstring | |
| Petición (Cuando) | |
| Qué se verifica primero (Entonces) | |
| Qué se verifica después ("y el stock no cambia") | |

## Parte B · Encuentra el test tramposo

Un agente escribió estos tests para la HU-04. Para cada uno digan si está **bien** o qué
**problema** tiene: no verifica lo que dice el criterio, no coincide con la spec, no se puede
rastrear a un criterio, prueba un mock en vez del sistema, cubre el criterio a medias, o lo
cambiaron para que pase.

```python
# (1)
def test_ca_04_1_reserva_valida(cliente):
    """CA-04.1 Reserva válida."""
    r = cliente.post("/api/v1/reservas", json={"sku": "BEB-001", "almacen": "LIM", "cantidad": 30})
    assert r.status_code == 201

# (2)
def test_ca_04_2_stock_insuficiente(cliente):
    """CA-04.2 Stock insuficiente."""
    r = cliente.post("/api/v1/reservas", json={"sku": "BEB-001", "almacen": "LIM", "cantidad": 150})
    assert r.status_code == 400

# (3)
def test_reserva_funciona(cliente):
    r = cliente.post("/api/v1/reservas", json={"sku": "BEB-001", "almacen": "AQP", "cantidad": 30})
    assert r.json()["disponible_restante"] == 0

# (4)
def test_ca_04_4_producto_inactivo(cliente, monkeypatch):
    """CA-04.4 Producto inactivo."""
    monkeypatch.setattr(StockService, "reservar", lambda *a: (_ for _ in ()).throw(
        ProductoInactivoError("ABA-003")))
    r = cliente.post("/api/v1/reservas", json={"sku": "ABA-003", "almacen": "LIM", "cantidad": 1})
    assert r.status_code == 409

# (5)
def test_ca_04_6_cantidad_invalida(cliente):
    """CA-04.6 Cantidad inválida."""
    r = cliente.post("/api/v1/reservas", json={"sku": "BEB-001", "almacen": "LIM", "cantidad": 0})
    assert r.status_code == 422

# (6) En el commit en rojo decía "disponible 100". Después de implementar dice:
def test_ca_04_2_mensaje(cliente):
    """CA-04.2 Stock insuficiente."""
    r = cliente.post("/api/v1/reservas", json={"sku": "BEB-001", "almacen": "LIM", "cantidad": 150})
    assert r.json()["detail"] == (
        "Stock insuficiente de BEB-001 en LIM: disponible 120, solicitado 150"
    )
```

Para el plenario: ¿cuál de los seis es el más peligroso y por qué?
