from datetime import date, datetime, time, timedelta

from app.domain.agenda import Disponibilidad, MedicoNoEncontradoError
from app.repositories.agenda_repository import AgendaRepository

INICIO = time(8, 0)
BLOQUE = timedelta(minutes=30)


class HorariosService:
    def __init__(self, repositorio: AgendaRepository) -> None:
        self._repo = repositorio

    def disponibles(self, codigo: str, fecha: date) -> Disponibilidad:
        medico = self._repo.obtener_medico(codigo)
        if medico is None or not medico.activo:
            raise MedicoNoEncontradoError(codigo)
        ocupados = {
            c.hora for c in self._repo.citas_del_dia(codigo, fecha) if c.estado != "anulada"
        }  # RN-A1.2
        libres = [h for h in self._bloques(fecha) if h not in ocupados]
        return Disponibilidad(medico=codigo, fecha=fecha, horarios=libres)

    @staticmethod
    def _bloques(fecha: date) -> list[str]:
        dia = fecha.weekday()
        if dia == 6:  # RN-A1.3: domingo sin atención
            return []
        fin = time(10, 0) if dia == 5 else time(12, 0)  # RN-A3.1: sábado de 08:00 a 10:00
        actual = datetime.combine(fecha, INICIO)
        limite = datetime.combine(fecha, fin)
        bloques = []
        while actual < limite:  # RN-A1.1
            bloques.append(actual.strftime("%H:%M"))
            actual += BLOQUE
        return bloques
