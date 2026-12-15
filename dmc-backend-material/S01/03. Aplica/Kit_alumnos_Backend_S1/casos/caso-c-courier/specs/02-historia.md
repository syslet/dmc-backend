# HU-C1 · Rastrear un envío

Como cliente quiero ver dónde está mi envío y por dónde pasó, para saber cuándo llega.

`GET /api/v1/envios/{codigo}`

## Reglas de negocio

- **RN-C1.1** Los eventos se muestran en orden cronológico, del más antiguo al más reciente
  (en los datos vienen desordenados).
- **RN-C1.2** `estado_actual` es el estado del evento más reciente.
- **RN-C1.3** `dias_en_transito` es la cantidad de días calendario entre la fecha del primer
  evento y la del último.
- **RN-C1.4** El código tiene el formato `RE-` seguido de 6 dígitos.

## Contrato

```json
{"codigo": "RE-104233", "origen": "Lima", "destino": "Cusco",
 "destinatario": {"nombre": "Lucía Mamani Quispe", "documento": "45678912"},
 "estado_actual": "EN_REPARTO", "dias_en_transito": 3,
 "eventos": [{"fecha_hora": "2026-12-10T09:15:00", "estado": "REGISTRADO", "lugar": "Lima"}]}
```

## Criterios de aceptación

```gherkin
Escenario: CA-C1.1 Envío en reparto
  Cuando consulto GET /api/v1/envios/RE-104233
  Entonces recibo 200, estado_actual "EN_REPARTO", dias_en_transito 3 y 4 eventos
  ordenados del más antiguo al más reciente

Escenario: CA-C1.2 Envío entregado
  Cuando consulto RE-104250
  Entonces el estado_actual es "ENTREGADO" y el último evento es en "Trujillo"

Escenario: CA-C1.3 Envío inexistente
  Cuando consulto RE-999999
  Entonces recibo 404 con detail "Envío RE-999999 no encontrado"

Escenario: CA-C1.4 Código inválido
  Cuando consulto "RE-12" o "re-104233"
  Entonces recibo 422
```
