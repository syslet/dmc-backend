# Cooperativa Ahorro Andino · creditos-api · sesión 2

Este repositorio es el caso de tu sala tal como quedó al terminar la sesión 1 (HU-B1 y el cambio
de alcance de G3), con el harness completo de pedidos-api: permisos, hook de ruff, `/verificar`,
el subagente `revisor` y la skill nueva `/hu-a-tests`.

1. `uv sync` y `uv run python -m pytest -q`: deben pasar 10 tests.
2. `git init`, `git add .` y `git commit -m "arranque sesion 2"`: así podrán ver con `git diff`
   si el agente toca los tests.
3. Lean `specs/04-historia-sesion2.md`: es la historia HU-B2 que van a implementar.
4. Sigan el guion del ejercicio G2.

`tests/conftest.py` ya reinicia los datos en cada test, porque la HU-B2 cambia datos.
