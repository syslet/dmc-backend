from datetime import datetime

from pydantic import BaseModel

PATRON_CODIGO = r"^RE-\d{6}$"  # RN-C1.4


class Destinatario(BaseModel):
    nombre: str
    documento: str


class Evento(BaseModel):
    fecha_hora: datetime
    estado: str
    lugar: str


class Envio(BaseModel):
    codigo: str
    origen: str
    destino: str
    destinatario: Destinatario
    eventos: list[Evento]


class Rastreo(BaseModel):
    codigo: str
    origen: str
    destino: str
    destinatario: Destinatario
    estado_actual: str
    dias_en_transito: int
    eventos: list[Evento]


class EnvioNoEncontradoError(Exception):
    def __init__(self, codigo: str) -> None:
        super().__init__(f"Envío {codigo} no encontrado")


def enmascarar_documento(documento: str) -> str:
    """RN-C3.1: solo se ven los 3 últimos dígitos."""
    return "*" * (len(documento) - 3) + documento[-3:]


def nombre_publico(nombre: str) -> str:
    """RN-C3.2: primer nombre y la inicial del primer apellido."""
    partes = nombre.split()
    return f"{partes[0]} {partes[1][0]}." if len(partes) > 1 else partes[0]
