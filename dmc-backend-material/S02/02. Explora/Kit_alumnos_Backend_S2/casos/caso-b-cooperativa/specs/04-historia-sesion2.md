# HU-B2 · Cronograma de pagos

Como asesor de crédito quiero entregar al socio el cronograma de pagos cuota por cuota, para que
vea cuánto de cada cuota es interés y cuánto reduce su deuda.

`POST /api/v1/cronogramas`

```json
{"producto": "CONSUMO", "monto": "10000.00", "plazo_meses": 12}
```

## Reglas de negocio

- **RN-B2.1** Se valida igual que la simulación (RN-B1.4 y producto existente) y la cuota se
  calcula igual (RN-B1.1 y RN-B1.2). El cronograma es del capital: no incluye el seguro.
- **RN-B2.2** Interés de la cuota k = saldo anterior × TEM, redondeado a 2 decimales (mitad hacia
  arriba). El saldo anterior de la cuota 1 es el monto.
- **RN-B2.3** Amortización = cuota − interés. Saldo = saldo anterior − amortización.
- **RN-B2.4** La última cuota se ajusta para que el saldo quede en `"0.00"`: su amortización es el
  saldo pendiente y su cuota es interés + amortización.
- **RN-B2.5** `total_intereses` es la suma de los intereses del cronograma (puede diferir por
  céntimos del de la simulación por el ajuste de la última cuota).

## Contrato de respuesta (201)

```json
{"producto": "CONSUMO", "monto": "10000.00", "plazo_meses": 12, "tem": "1.3888",
 "cuota": "910.46", "total_intereses": "925.56",
 "cuotas": [{"numero": 1, "cuota": "910.46", "interes": "138.88", "amortizacion": "771.58",
             "saldo": "9228.42"}]}
```

## Criterios de aceptación

```gherkin
Escenario: CA-B2.1 Cronograma de consumo
  Cuando pido el cronograma de CONSUMO por 10000.00 a 12 meses
  Entonces recibo 201 con 12 cuotas y total_intereses "925.56"
  Y la cuota 1 tiene interes "138.88", amortizacion "771.58" y saldo "9228.42"
  Y la cuota 12 tiene cuota "910.50", interes "12.47", amortizacion "898.03" y saldo "0.00"

Escenario: CA-B2.2 Cronograma de microempresa
  Cuando pido el cronograma de MICROEMPRESA por 5000.00 a 6 meses
  Entonces recibo cuota "886.88", 6 cuotas, la última de "886.86" y total_intereses "321.26"

Escenario: CA-B2.3 La deuda se paga completa
  Cuando pido el cronograma de VEHICULAR por 45000.00 a 48 meses
  Entonces recibo 48 cuotas, la suma de las amortizaciones es 45000.00
  y el saldo de la última cuota es "0.00"

Escenario: CA-B2.4 Monto fuera de rango
  Cuando pido el cronograma de CONSUMO por 300.00 a 12 meses
  Entonces recibo 422 con detail "Monto fuera de rango para CONSUMO: 500.00 a 30000.00"

Escenario: CA-B2.5 Plazo fuera de rango
  Cuando pido el cronograma de MICROEMPRESA por 5000.00 a 30 meses
  Entonces recibo 422 con detail "Plazo fuera de rango para MICROEMPRESA: 6 a 24 meses"

Escenario: CA-B2.6 Producto inexistente
  Cuando pido el cronograma de LEASING por 10000.00 a 12 meses
  Entonces recibo 404 con detail "Producto de crédito LEASING no encontrado"
```
