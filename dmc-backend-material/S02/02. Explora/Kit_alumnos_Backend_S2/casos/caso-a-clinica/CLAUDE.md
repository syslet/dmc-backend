# citas-api · Clínica San Gabriel

API de horarios y citas. Visión en @specs/00-vision.md, convenciones en
@specs/01-convenciones.md, historia en `specs/02-historia.md`.

## Comandos

- `uv sync` · tests `uv run python -m pytest -q`
- estilo `uv run python -m ruff check .` y `uv run python -m ruff format --check .`

## Arquitectura

- `api/routers` → `services` → `repositories` → `domain`. Routers sin reglas de negocio.
- Servicios sin FastAPI: lanzan errores de dominio y el router los traduce a 404.
- Repositorios detrás de un Protocol, creados solo en `app/api/dependencias.py`.
- Fechas con `datetime.date`, horas como texto `HH:MM`.

## Cómo trabajamos

- Plan primero; un test por criterio con su ID (`CA-A1.x`) en el docstring.
- Si un test falla, corrige el código, no el test.

## Nunca

- Editar `specs/` ni `data/`, hacer `git push` ni leer `.env`.
