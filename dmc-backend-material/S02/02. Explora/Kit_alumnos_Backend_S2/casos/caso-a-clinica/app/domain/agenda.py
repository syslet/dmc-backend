from datetime import date

from pydantic import BaseModel, Field

PATRON_MEDICO = r"^MED-\d{3}$"  # RN-A1.4


class Medico(BaseModel):
    codigo: str = Field(pattern=PATRON_MEDICO)
    nombre: str
    especialidad: str
    activo: bool = True


class Cita(BaseModel):
    medico: str
    fecha: date
    hora: str
    paciente: str
    estado: str


class Disponibilidad(BaseModel):
    medico: str
    fecha: date
    horarios: list[str]


class MedicoNoEncontradoError(Exception):
    def __init__(self, codigo: str) -> None:
        super().__init__(f"Médico {codigo} no encontrado")
        self.codigo = codigo
