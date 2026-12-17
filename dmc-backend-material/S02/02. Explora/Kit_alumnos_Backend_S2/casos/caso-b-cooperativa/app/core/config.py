from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Configuracion:
    nombre_servicio: str = "creditos-api"
    version: str = "0.1.0"
    prefijo_api: str = "/api/v1"
    carpeta_datos: Path = RAIZ / "data"


configuracion = Configuracion()
