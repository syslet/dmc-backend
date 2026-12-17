---
name: verificar
description: Corre la definición de terminado (tests y estilo) y reporta el resultado en una tabla. Úsala al terminar cada tarea o cuando el usuario escriba /verificar.
---

# Verificar la definición de terminado

1. Ejecuta `uv run python -m pytest -q`.
2. Ejecuta `uv run python -m ruff check .`.
3. Ejecuta `uv run python -m ruff format --check .`.

Responde con una tabla de 3 filas (paso, resultado OK o FALLA, detalle breve).
Si algo falla, explica la causa probable y propone la corrección, pero no la apliques sin permiso.
No modifiques tests para que pasen.
