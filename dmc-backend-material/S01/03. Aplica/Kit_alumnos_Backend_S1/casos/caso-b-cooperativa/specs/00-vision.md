# Cooperativa Ahorro Andino · Visión

Cooperativa de ahorro y crédito de Huancayo con 18 000 socios. Los asesores simulan cuotas en
un Excel distinto por agencia y los montos no coinciden con los del sistema central.

Construimos `creditos-api`, la API única de simulación que usarán la web y las agencias.

Entidad principal: **Producto de crédito** (código, nombre, TEA en %, monto mínimo y máximo,
plazo mínimo y máximo en meses). Los productos vigentes están en `data/productos_credito.json`.
