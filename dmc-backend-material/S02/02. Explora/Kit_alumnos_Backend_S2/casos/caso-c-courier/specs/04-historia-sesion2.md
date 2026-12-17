# HU-C2 · Registrar un evento del envío

Como operador de agencia quiero registrar cada movimiento del envío, para que el rastreo que ve el
cliente esté al día sin llamar a la central.

`POST /api/v1/envios/{codigo}/eventos`

```json
{"fecha_hora": "2026-12-14T10:30:00", "estado": "ENTREGADO", "lugar": "Cusco"}
```

## Reglas de negocio

- **RN-C2.1** El estado es uno de `EN_RUTA`, `EN_REPARTO`, `ENTREGADO` o `INCIDENCIA`; si no, 422.
  `REGISTRADO` solo lo pone el sistema al crear el envío. El lugar no puede ir vacío.
- **RN-C2.2** La fecha debe ser posterior al último evento del envío; si no, 422 con el detail
  `"La fecha 2026-12-12T10:00:00 no es posterior al último evento del envío RE-104233"`.
- **RN-C2.3** Un envío `ENTREGADO` ya no acepta eventos: 409 con el detail
  `"El envío RE-104250 ya fue entregado"`.
- **RN-C2.4** Si el envío no existe, 404 `"Envío RE-999999 no encontrado"`. El código sigue el
  formato de RN-C1.4.
- **RN-C2.5** La respuesta es el rastreo actualizado, igual que en la HU-C1 (con los datos del
  destinatario protegidos).

## Contrato de respuesta (201)

El mismo de `GET /api/v1/envios/{codigo}`, ya con el evento nuevo.

## Criterios de aceptación

```gherkin
Escenario: CA-C2.1 Entrega en destino
  Cuando registro en RE-104233 el evento 2026-12-14T10:30:00 ENTREGADO en Cusco
  Entonces recibo 201 con estado_actual "ENTREGADO", dias_en_transito 4 y 5 eventos
  Y al consultar GET /api/v1/envios/RE-104233 el estado_actual es "ENTREGADO"

Escenario: CA-C2.2 Primer movimiento
  Cuando registro en RE-104261 el evento 2026-12-12T18:00:00 EN_RUTA en Arequipa
  Entonces recibo 201 con estado_actual "EN_RUTA" y dias_en_transito 0

Escenario: CA-C2.3 Envío ya entregado
  Cuando registro en RE-104250 el evento 2026-12-12T09:00:00 INCIDENCIA en Trujillo
  Entonces recibo 409 con detail "El envío RE-104250 ya fue entregado"

Escenario: CA-C2.4 Fecha anterior al último evento
  Cuando registro en RE-104233 el evento 2026-12-12T10:00:00 EN_RUTA en Cusco
  Entonces recibo 422 con detail
  "La fecha 2026-12-12T10:00:00 no es posterior al último evento del envío RE-104233"

Escenario: CA-C2.5 Envío inexistente
  Cuando registro un evento en RE-999999
  Entonces recibo 404 con detail "Envío RE-999999 no encontrado"

Escenario: CA-C2.6 Estado no permitido
  Cuando registro en RE-104233 un evento con estado "PERDIDO" o "REGISTRADO"
  Entonces recibo 422
```
