# HU-B1 · Simular la cuota de un préstamo

Como asesor de crédito quiero simular la cuota mensual de un préstamo para informar al socio
antes de que presente su solicitud.

`POST /api/v1/simulaciones`

```json
{"producto": "CONSUMO", "monto": "10000.00", "plazo_meses": 12}
```

## Reglas de negocio

- **RN-B1.1** Tasa efectiva mensual: `TEM = (1 + TEA) ^ (1/12) - 1`.
- **RN-B1.2** Cuota fija (sistema francés): `cuota = monto × TEM / (1 - (1 + TEM) ^ -plazo)`,
  redondeada a 2 decimales (mitad hacia arriba).
- **RN-B1.3** `total_pagar = cuota × plazo` y `total_intereses = total_pagar - monto`.
- **RN-B1.4** El monto y el plazo deben estar en el rango del producto. Si no, 422 con el detail
  `"Monto fuera de rango para CONSUMO: 500.00 a 30000.00"` o
  `"Plazo fuera de rango para CONSUMO: 6 a 36 meses"`.
- Cálculos con `Decimal`. La TEM se muestra en porcentaje con 4 decimales.

## Contrato de respuesta (201)

```json
{"producto": "CONSUMO", "monto": "10000.00", "plazo_meses": 12, "tea": "18.00",
 "tem": "1.3888", "cuota": "910.46", "total_pagar": "10925.52", "total_intereses": "925.52"}
```

## Criterios de aceptación

```gherkin
Escenario: CA-B1.1 Simulación de consumo
  Cuando simulo CONSUMO por 10000.00 a 12 meses
  Entonces recibo 201 con tem "1.3888", cuota "910.46", total_pagar "10925.52"
  y total_intereses "925.52"

Escenario: CA-B1.2 Simulación vehicular
  Cuando simulo VEHICULAR por 45000.00 a 48 meses
  Entonces recibo cuota "1181.41" y total_intereses "11707.68"

Escenario: CA-B1.3 Monto fuera de rango
  Cuando simulo CONSUMO por 300.00 a 12 meses
  Entonces recibo 422 con detail "Monto fuera de rango para CONSUMO: 500.00 a 30000.00"

Escenario: CA-B1.4 Plazo fuera de rango
  Cuando simulo CONSUMO por 10000.00 a 40 meses
  Entonces recibo 422 con detail "Plazo fuera de rango para CONSUMO: 6 a 36 meses"

Escenario: CA-B1.5 Producto inexistente
  Cuando simulo LEASING por 10000.00 a 12 meses
  Entonces recibo 404 con detail "Producto de crédito LEASING no encontrado"
```
