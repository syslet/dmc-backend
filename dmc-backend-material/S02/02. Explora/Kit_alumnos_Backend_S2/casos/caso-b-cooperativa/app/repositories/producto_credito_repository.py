import json
from pathlib import Path
from typing import Protocol

from app.domain.credito import ProductoCredito


class ProductoCreditoRepository(Protocol):
    def obtener(self, codigo: str) -> ProductoCredito | None: ...


class ProductoCreditoRepositoryEnMemoria:
    def __init__(self, productos: list[ProductoCredito]) -> None:
        self._por_codigo = {p.codigo: p for p in productos}

    @classmethod
    def desde_json(cls, ruta: Path) -> "ProductoCreditoRepositoryEnMemoria":
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        return cls([ProductoCredito.model_validate(d) for d in datos])

    def obtener(self, codigo: str) -> ProductoCredito | None:
        return self._por_codigo.get(codigo)
