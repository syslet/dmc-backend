# Convenciones técnicas de creditos-api

## Stack

- Python 3.12 o superior con **uv**. FastAPI + Pydantic v2. pytest + httpx. ruff (`line-length = 100`).

## Comandos (PowerShell, macOS y Linux)

| Para qué | Comando |
|---|---|
| Instalar dependencias | `uv sync` |
| Tests | `uv run python -m pytest -q` |
| Estilo | `uv run python -m ruff check .` y `uv run python -m ruff format --check .` |
| API local | `uv run uvicorn app.main:app --reload` |

## Arquitectura en capas

`app/api/routers` (solo HTTP) → `app/services` (reglas de negocio, sin FastAPI) →
`app/repositories` (datos detrás de un Protocol) → `app/domain` (modelos y errores).
Los servicios y repositorios se crean solo en `app/api/dependencias.py`.

## Convenciones de la API

- Prefijo `/api/v1`. Recursos en plural y en español.
- Montos con `Decimal`, serializados como string con 2 decimales.
- 404 con `{"detail": "<Recurso> <id> no encontrado"}`; 422 para formato o regla de entrada inválida.

## Definición de terminado

1. Un test por criterio de aceptación, con su ID en el docstring.
2. pytest en verde y ruff limpio.

## Reglas para agentes

- `specs/` y `data/` no se modifican desde el agente.
- Nada de `git push` desde el agente.
