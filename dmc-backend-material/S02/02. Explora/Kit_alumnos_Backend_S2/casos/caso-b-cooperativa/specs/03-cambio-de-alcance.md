# Cambio de alcance · Cooperativa Ahorro Andino

**De:** Gerencia de riesgos · **Para:** equipo de creditos-api

La SBS nos observó que la simulación no muestra el seguro de desgravamen. Debe aparecer desde hoy.

- **RN-B3.1** Seguro de desgravamen mensual = 0.06 % del monto, redondeado a 2 decimales.
  Se agregan los campos `seguro_mensual` y `cuota_total` (cuota + seguro).
- **RN-B3.2** `total_pagar` pasa a ser `cuota_total × plazo`. `total_intereses` no cambia:
  sigue siendo `cuota × plazo - monto`.

```gherkin
Escenario: CA-B3.1 Simulación con seguro
  Cuando simulo CONSUMO por 10000.00 a 12 meses
  Entonces recibo cuota "910.46", seguro_mensual "6.00", cuota_total "916.46",
  total_pagar "10997.52" y total_intereses "925.52"
```

CA-B1.1 queda actualizado: su total_pagar ahora es "10997.52".
