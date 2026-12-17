---
name: hu-a-tests
description: Convierte los criterios Gherkin de una historia de usuario en tests de pytest, uno por criterio, con su ID en el docstring, antes de escribir el código. Úsala cuando el usuario escriba /hu-a-tests seguido del ID de la historia (por ejemplo /hu-a-tests HU-03).
---

# De criterios Gherkin a tests

Historia pedida: $ARGUMENTS

1. Busca la historia en `specs/` (por su ID) y lista sus criterios `CA-xx.y`. Si no la encuentras,
   detente y pregunta.
2. Crea `tests/test_<recurso>.py` (o agrega al existente) con **un test por criterio**:
   - nombre `test_ca_xx_y_<resumen>` y docstring que empiece con el ID: `"""CA-03.1 ..."""`;
   - usa el fixture `cliente` de `tests/conftest.py` y los valores exactos del criterio;
   - si el criterio dice "y el stock no cambia" o similar, verifícalo con una segunda consulta;
   - si un criterio tiene varios ejemplos ("0 o -5"), usa `pytest.mark.parametrize`.
3. No escribas código de la aplicación: solo tests.
4. Corre `uv run python -m pytest -q` y confirma que los tests nuevos **fallan** (rojo) por la
   razón correcta (404 o 405 porque el endpoint no existe), no por un error de sintaxis.
5. Responde con una tabla: criterio, nombre del test, estado (rojo esperado). Si un criterio es
   ambiguo o no se puede verificar, dilo en vez de inventar un valor.
