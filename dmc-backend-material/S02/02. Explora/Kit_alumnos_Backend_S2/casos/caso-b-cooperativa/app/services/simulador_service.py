from decimal import ROUND_HALF_UP, Decimal

from app.domain.credito import (
    FueraDeRangoError,
    ProductoNoEncontradoError,
    Simulacion,
    SolicitudSimulacion,
)
from app.repositories.producto_credito_repository import ProductoCreditoRepository

CENTIMO = Decimal("0.01")
TASA_SEGURO = Decimal("0.0006")  # 0.06 % mensual del monto


class SimuladorService:
    def __init__(self, repositorio: ProductoCreditoRepository) -> None:
        self._repo = repositorio

    def simular(self, solicitud: SolicitudSimulacion) -> Simulacion:
        producto = self._repo.obtener(solicitud.producto)
        if producto is None:
            raise ProductoNoEncontradoError(solicitud.producto)
        monto, plazo_meses = solicitud.monto, solicitud.plazo_meses
        if not producto.monto_min <= monto <= producto.monto_max:  # RN-B1.4
            raise FueraDeRangoError(
                f"Monto fuera de rango para {producto.codigo}: "
                f"{producto.monto_min:.2f} a {producto.monto_max:.2f}"
            )
        if not producto.plazo_min <= plazo_meses <= producto.plazo_max:  # RN-B1.4
            raise FueraDeRangoError(
                f"Plazo fuera de rango para {producto.codigo}: "
                f"{producto.plazo_min} a {producto.plazo_max} meses"
            )
        tem = (1 + producto.tea / 100) ** (Decimal(1) / Decimal(12)) - 1  # RN-B1.1
        cuota = (monto * tem / (1 - (1 + tem) ** -plazo_meses)).quantize(
            CENTIMO, ROUND_HALF_UP
        )  # RN-B1.2
        seguro = (monto * TASA_SEGURO).quantize(CENTIMO, ROUND_HALF_UP)  # RN-B3.1
        cuota_total = cuota + seguro
        total_pagar = cuota_total * plazo_meses  # RN-B3.2
        total_intereses = cuota * plazo_meses - monto
        return Simulacion(
            producto=producto.codigo,
            monto=monto,
            plazo_meses=plazo_meses,
            tea=producto.tea,
            tem=(tem * 100).quantize(Decimal("0.0001"), ROUND_HALF_UP),
            cuota=cuota,
            seguro_mensual=seguro,
            cuota_total=cuota_total,
            total_pagar=total_pagar,
            total_intereses=total_intereses,
        )
