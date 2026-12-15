# Prompts del ejercicio en conjunto · pedidos-api

Úsalos en orden, cuando el docente lo indique. Cada uno se pega tal cual en Claude Code u OpenCode.

## P1 · Explorar (en modo plan)

```text
Lee specs/00-vision.md, specs/01-convenciones.md y specs/02-historias-sesion1.md.
No crees ni modifiques archivos. Resume en 5 viñetas qué sistema vamos a construir, el stack y
la arquitectura. Luego lista entre 2 y 4 dudas o ambigüedades que encuentres en las specs.
```

## P2 · Ajustar el CLAUDE.md (después de /init)

```text
Reescribe el CLAUDE.md que generó /init para que tenga 40 líneas o menos. Debe incluir:
1) los comandos de specs/01-convenciones.md tal como están escritos,
2) la regla de capas como innegociable,
3) cómo trabajamos: plan primero, un test por criterio con su ID en el docstring, si un test
   falla se corrige el código y no el test,
4) una sección "Nunca": editar specs/ o data/, hacer git push, leer .env.
Enlaza @specs/01-convenciones.md en vez de copiar su contenido.
```

## P3 · Planificar la HU-01 (en modo plan)

```text
Planifica solo la HU-01 de specs/02-historias-sesion1.md. Crea el esqueleto en capas de
specs/01-convenciones.md con uv (pyproject.toml, sin requirements.txt), el endpoint
GET /api/v1/health y 2 tests, uno por criterio (CA-01.1 y CA-01.2) con su ID en el docstring.
Muestra el árbol de archivos que vas a crear y espera mi aprobación.
```

## P4 · Ejecutar

```text
Ejecuta el plan aprobado. Al terminar corre uv sync, uv run python -m pytest -q y
uv run python -m ruff check . y muéstrame el resultado.
```

## P5 · Configurar el harness

```text
Configura el harness de este proyecto:
1) .claude/settings.json con permisos. allow: "uv run python -m pytest", "uv run python -m ruff",
   "uv sync", "git status", "git diff", "git log". ask: "git commit", "uv add".
   deny: "git push", leer .env y .env.*, editar specs/** y data/**.
2) Un hook PostToolUse para Edit|Write que ejecute: uv run python .claude/hooks/post_edit.py
   El script, en Python, lee el JSON de stdin, y si el archivo editado es .py corre
   "python -m ruff format" y "python -m ruff check --fix" sobre él. Si quedan errores, los
   imprime en stderr y sale con código 2.
3) Una skill en .claude/skills/verificar/SKILL.md que corra los tests, ruff check y
   ruff format --check, y responda con una tabla de 3 filas (paso, OK o FALLA, detalle).
No modifiques el código de la aplicación.
```

## P6 · Revisar y guardar

```text
Muéstrame git diff --stat y verifica que exista un .gitignore con .venv/ y las cachés de
Python, pytest y ruff. Propón un mensaje de commit en español con el formato de las
convenciones y haz el commit.
```
