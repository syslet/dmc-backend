# HU-A2 · Reservar una cita

Como operadora del call center quiero reservar una cita en un horario libre, para que el paciente
no tenga que venir a la clínica a separarla.

`POST /api/v1/citas`

```json
{"medico": "MED-003", "fecha": "2026-12-16", "hora": "09:00", "paciente": "P-2001"}
```

## Reglas de negocio

- **RN-A2.1** La hora debe ser un bloque de atención de esa fecha según las reglas vigentes
  (RN-A1.1 y RN-A3.1). Si no, 422 con el detail
  `"La hora 12:00 no es un bloque de atención del 2026-12-16"`.
- **RN-A2.2** Si el bloque ya tiene una cita `programada`, 409 con el detail
  `"El bloque 08:00 del 2026-12-16 ya está ocupado para MED-001"`. Una cita `anulada` no ocupa
  el bloque.
- **RN-A2.3** El médico debe existir y estar activo; si no, 404 `"Médico MED-999 no encontrado"`.
- **RN-A2.4** El código del paciente tiene el formato `P-0000` y el del médico `MED-000`; si no,
  422.
- **RN-A2.5** La cita nueva queda `programada` y su bloque deja de aparecer en la consulta de
  horarios (HU-A1).

## Contrato de respuesta (201)

```json
{"medico": "MED-003", "fecha": "2026-12-16", "hora": "09:00", "paciente": "P-2001",
 "estado": "programada"}
```

## Criterios de aceptación

```gherkin
Escenario: CA-A2.1 Reserva en un bloque libre
  Cuando reservo MED-003 el 2026-12-16 a las 09:00 para P-2001
  Entonces recibo 201 con estado "programada"
  Y al consultar los horarios de MED-003 el 2026-12-16 recibo 7 horarios, sin "09:00"

Escenario: CA-A2.2 Bloque ocupado
  Cuando reservo MED-001 el 2026-12-16 a las 08:00 para P-2002
  Entonces recibo 409 con detail "El bloque 08:00 del 2026-12-16 ya está ocupado para MED-001"

Escenario: CA-A2.3 Bloque de una cita anulada
  Cuando reservo MED-001 el 2026-12-15 a las 10:00 para P-2003
  Entonces recibo 201 con estado "programada"

Escenario: CA-A2.4 Hora fuera de la jornada
  Cuando reservo MED-002 el 2026-12-16 a las 12:00
  Entonces recibo 422 con detail "La hora 12:00 no es un bloque de atención del 2026-12-16"
  Y si reservo MED-002 el 2026-12-20 (domingo) a las 08:00
  Entonces recibo 422 con detail "La hora 08:00 no es un bloque de atención del 2026-12-20"

Escenario: CA-A2.5 Médico inexistente
  Cuando reservo MED-999 el 2026-12-16 a las 09:00
  Entonces recibo 404 con detail "Médico MED-999 no encontrado"

Escenario: CA-A2.6 Datos con formato inválido
  Cuando reservo con paciente "1234" o con médico "med-1"
  Entonces recibo 422
```
