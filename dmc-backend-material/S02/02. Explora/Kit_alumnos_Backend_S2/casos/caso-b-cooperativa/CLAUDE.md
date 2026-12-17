# creditos-api · Cooperativa Ahorro Andino

API de simulación de créditos. Visión en @specs/00-vision.md, convenciones en
@specs/01-convenciones.md, historia en `specs/02-historia.md`.

## Comandos

- `uv sync` · tests `uv run python -m pytest -q`
- estilo `uv run python -m ruff check .` y `uv run python -m ruff format --check .`

## Arquitectura

- `api/routers` → `services` → `repositories` → `domain`. El cálculo vive en el servicio.
- Errores de dominio sin FastAPI; el router los traduce (404 producto, 422 rango).
- Todo monto y tasa con `Decimal`, nunca float. Redondeo ROUND_HALF_UP a 2 decimales.
- Montos como string con 2 decimales en el JSON; la TEM con 4 decimales.

## Cómo trabajamos

- Plan primero; un test por criterio con su ID (`CA-B1.x`) en el docstring.
- Si un test falla, corrige el código, no el test.

## Nunca

- Editar `specs/` ni `data/`, hacer `git push` ni leer `.env`.
