# rastreo-api · RutaExpress

API pública de rastreo de envíos. Visión en @specs/00-vision.md, convenciones en
@specs/01-convenciones.md, historia en `specs/02-historia.md`.

## Comandos

- `uv sync` · tests `uv run python -m pytest -q`
- estilo `uv run python -m ruff check .` y `uv run python -m ruff format --check .`

## Arquitectura

- `api/routers` → `services` → `repositories` → `domain`. Orden y cálculos en el servicio.
- Errores de dominio sin FastAPI; el router los traduce a 404.
- Repositorios detrás de un Protocol, creados solo en `app/api/dependencias.py`.
- Fechas con `datetime`; nunca compares fechas como texto.

## Cómo trabajamos

- Plan primero; un test por criterio con su ID (`CA-C1.x`) en el docstring.
- Si un test falla, corrige el código, no el test.

## Nunca

- Editar `specs/` ni `data/`, hacer `git push` ni leer `.env`.
