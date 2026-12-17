# RutaExpress · Visión

Empresa de courier que mueve paquetes entre Lima, Trujillo, Arequipa y Cusco. Cada consulta
de un cliente pasa hoy por WhatsApp y un operador que revisa 3 sistemas.

Construimos `rastreo-api`, la API que alimentará la página pública de rastreo.

Entidades: **Envío** (código `RE-000000`, origen, destino, destinatario con nombre y documento) y
**Evento** (fecha y hora, estado, lugar). Estados: `REGISTRADO`, `EN_RUTA`, `EN_REPARTO`,
`ENTREGADO`. Los datos están en `data/envios.json`.
