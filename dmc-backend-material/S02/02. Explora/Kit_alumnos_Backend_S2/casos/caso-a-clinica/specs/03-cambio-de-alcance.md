# Cambio de alcance · Clínica San Gabriel

**De:** Dirección médica · **Para:** equipo de citas-api

Desde enero atenderemos los sábados por la mañana. Por favor ajusten la consulta de horarios.

- **RN-A3.1** (reemplaza a RN-A1.3) Los sábados se atiende de 08:00 a 10:00, en bloques de
  30 minutos. Los domingos no hay atención.

```gherkin
Escenario: CA-A3.1 Sábado con una cita
  Cuando consulto los horarios de MED-002 el 2026-12-19 (sábado)
  Entonces recibo 3 horarios: 08:00, 09:00 y 09:30

Escenario: CA-A3.2 Domingo
  Cuando consulto los horarios de MED-001 el 2026-12-20 (domingo)
  Entonces recibo una lista vacía
```

El criterio CA-A1.3 queda reemplazado por estos dos.
