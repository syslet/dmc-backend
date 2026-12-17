import pytest
from fastapi.testclient import TestClient

from app.api.dependencias import obtener_repositorio
from app.main import app


@pytest.fixture(autouse=True)
def datos_frescos():
    """Desde la sesión 2 hay endpoints que cambian datos: cada test parte de los JSON originales."""
    obtener_repositorio.cache_clear()
    yield
    obtener_repositorio.cache_clear()


@pytest.fixture
def cliente() -> TestClient:
    return TestClient(app)
