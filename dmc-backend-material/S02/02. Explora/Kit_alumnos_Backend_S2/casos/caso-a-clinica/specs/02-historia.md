# HU-A1 · Consultar horarios disponibles de un médico

Como operadora del call center quiero ver los horarios libres de un médico en una fecha,
para no ofrecer un horario ya ocupado.

`GET /api/v1/medicos/{codigo}/horarios?fecha=AAAA-MM-DD`

## Reglas de negocio

- **RN-A1.1** La jornada es de lunes a viernes de 08:00 a 12:00, en bloques de 30 minutos
  (el último bloque empieza a las 11:30).
- **RN-A1.2** Un bloque con una cita `programada` no se ofrece. Una cita `anulada` libera el bloque.
- **RN-A1.3** Sábados y domingos no hay atención: la lista sale vacía.
- **RN-A1.4** El código del médico tiene el formato `MED-000`.

## Contrato

```json
{"medico": "MED-001", "fecha": "2026-12-15", "horarios": ["08:30", "09:00"]}
```

## Criterios de aceptación

```gherkin
Escenario: CA-A1.1 Médico con citas ese día
  Cuando consulto los horarios de MED-001 el 2026-12-15
  Entonces recibo 200 con 6 horarios: 08:30, 09:00, 10:00, 10:30, 11:00 y 11:30

Escenario: CA-A1.2 Médico sin citas ese día
  Cuando consulto los horarios de MED-003 el 2026-12-15
  Entonces recibo los 8 bloques, de 08:00 a 11:30

Escenario: CA-A1.3 Fin de semana
  Cuando consulto los horarios de MED-002 el 2026-12-19 (sábado)
  Entonces recibo una lista vacía

Escenario: CA-A1.4 Médico inexistente
  Cuando consulto los horarios de MED-999 el 2026-12-15
  Entonces recibo 404 con detail "Médico MED-999 no encontrado"

Escenario: CA-A1.5 Entrada inválida
  Cuando consulto con el código "med-1" o con la fecha "15-12-2026"
  Entonces recibo 422
```
