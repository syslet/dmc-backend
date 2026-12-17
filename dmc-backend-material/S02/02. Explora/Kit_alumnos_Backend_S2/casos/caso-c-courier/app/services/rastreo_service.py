from app.domain.envio import (
    Destinatario,
    EnvioNoEncontradoError,
    Rastreo,
    enmascarar_documento,
    nombre_publico,
)
from app.repositories.envio_repository import EnvioRepository


class RastreoService:
    def __init__(self, repositorio: EnvioRepository) -> None:
        self._repo = repositorio

    def rastrear(self, codigo: str) -> Rastreo:
        envio = self._repo.obtener(codigo)
        if envio is None:
            raise EnvioNoEncontradoError(codigo)
        eventos = sorted(envio.eventos, key=lambda e: e.fecha_hora)  # RN-C1.1
        dias = (eventos[-1].fecha_hora.date() - eventos[0].fecha_hora.date()).days  # RN-C1.3
        return Rastreo(
            codigo=envio.codigo,
            origen=envio.origen,
            destino=envio.destino,
            destinatario=Destinatario(
                nombre=nombre_publico(envio.destinatario.nombre),
                documento=enmascarar_documento(envio.destinatario.documento),
            ),
            estado_actual=eventos[-1].estado,  # RN-C1.2
            dias_en_transito=dias,
            eventos=eventos,
        )
