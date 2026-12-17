# Cambio de alcance · RutaExpress

**De:** Oficial de protección de datos · **Para:** equipo de rastreo-api

La página de rastreo es pública: cualquiera con el código ve el nombre completo y el DNI del
destinatario. Eso incumple la Ley 29733 de protección de datos personales. Corríjanlo hoy.

- **RN-C3.1** El documento del destinatario se muestra enmascarado: solo los 3 últimos dígitos
  quedan visibles (`"45678912"` → `"*****912"`).
- **RN-C3.2** El nombre se muestra como primer nombre e inicial del primer apellido
  (`"Lucía Mamani Quispe"` → `"Lucía M."`).

```gherkin
Escenario: CA-C3.1 Destinatario protegido
  Cuando consulto RE-104233
  Entonces el destinatario es {"nombre": "Lucía M.", "documento": "*****912"}

Escenario: CA-C3.2 Documento de 11 dígitos (RUC)
  Cuando consulto RE-104261
  Entonces el documento es "********567"
```
