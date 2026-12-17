import json
from pathlib import Path
from typing import Protocol

from app.domain.envio import Envio


class EnvioRepository(Protocol):
    def obtener(self, codigo: str) -> Envio | None: ...


class EnvioRepositoryEnMemoria:
    def __init__(self, envios: list[Envio]) -> None:
        self._por_codigo = {e.codigo: e for e in envios}

    @classmethod
    def desde_json(cls, ruta: Path) -> "EnvioRepositoryEnMemoria":
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        return cls([Envio.model_validate(d) for d in datos])

    def obtener(self, codigo: str) -> Envio | None:
        return self._por_codigo.get(codigo)
