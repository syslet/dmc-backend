# Clínica San Gabriel · Visión

Clínica privada de Arequipa con 3 especialidades. Hoy las citas se dan por teléfono y una hoja
compartida; el 15 % de las llamadas termina en una cita cruzada con otra ya tomada.

Construimos `citas-api`, una API que el call center y la web usarán para ofrecer solo
horarios libres.

Entidades: **Médico** (código `MED-000`, nombre, especialidad, activo) y **Cita** (médico,
fecha, hora de inicio, paciente, estado `programada` o `anulada`).
