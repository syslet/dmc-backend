import json
from datetime import date
from pathlib import Path
from typing import Protocol

from app.domain.agenda import Cita, Medico


class AgendaRepository(Protocol):
    def obtener_medico(self, codigo: str) -> Medico | None: ...

    def citas_del_dia(self, codigo: str, fecha: date) -> list[Cita]: ...


class AgendaRepositoryEnMemoria:
    def __init__(self, medicos: list[Medico], citas: list[Cita]) -> None:
        self._medicos = {m.codigo: m for m in medicos}
        self._citas = citas

    @classmethod
    def desde_json(cls, carpeta: Path) -> "AgendaRepositoryEnMemoria":
        medicos = json.loads((carpeta / "medicos.json").read_text(encoding="utf-8"))
        citas = json.loads((carpeta / "citas.json").read_text(encoding="utf-8"))
        return cls(
            [Medico.model_validate(m) for m in medicos], [Cita.model_validate(c) for c in citas]
        )

    def obtener_medico(self, codigo: str) -> Medico | None:
        return self._medicos.get(codigo)

    def citas_del_dia(self, codigo: str, fecha: date) -> list[Cita]:
        return [c for c in self._citas if c.medico == codigo and c.fecha == fecha]
