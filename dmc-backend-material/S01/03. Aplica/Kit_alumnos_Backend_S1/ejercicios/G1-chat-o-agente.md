# G1 · ¿Chat o agente? (en grupo)

## Parte A · Clasifica 6 tareas

Para cada tarea elijan: **chat**, **agente supervisado** o **agente autónomo con salvaguardas**,
y escriban una frase que lo justifique. Piensen en tres preguntas: ¿toca varios archivos?,
¿se puede verificar de forma automática?, ¿cuánto cuesta un error?

| # | Tarea | Modalidad | Por qué |
|---|---|---|---|
| 1 | Explicar la diferencia entre `@lru_cache` y `@cache` | | |
| 2 | Renombrar `precio` a `precio_unitario` en 14 archivos y actualizar los tests | | |
| 3 | Decidir entre PostgreSQL y MongoDB para el inventario | | |
| 4 | Corregir un test que falla de forma intermitente en CI | | |
| 5 | Redactar un correo a un cliente sobre un retraso | | |
| 6 | Migrar los datos de 50 tablas legadas | | |

## Parte B · Encuentra el harness

Este es un fragmento real de una sesión con un agente. Indiquen qué componente del harness
(instrucciones, herramientas, permisos, contexto, retroalimentación, orquestación) aparece en
cada línea marcada, y cuál de los seis no aparece.

```text
> Agrega el filtro por categoría al catálogo
(a) Read(CLAUDE.md)
(b) Read(app/services/catalogo_service.py)   Grep("categoria")
(c) Edit(app/services/catalogo_service.py)
(d) Bash(uv run python -m pytest -q)  ->  1 failed
(e) Edit(app/services/catalogo_service.py)
(f) Bash(uv run python -m pytest -q)  ->  14 passed
(g) Bash(git commit -m "feat: filtro por categoría")
    ? ¿Permitir esta acción? [y/n]
```

El vocero comparte en el plenario la tarea en la que más discutieron.
