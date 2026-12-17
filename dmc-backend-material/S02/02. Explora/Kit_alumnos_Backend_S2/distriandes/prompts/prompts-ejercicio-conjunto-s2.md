# Prompts del ejercicio en conjunto · pedidos-api · Sesión 2

Úsalos en orden, cuando el docente lo indique. Cada uno se pega tal cual en Claude Code u
OpenCode, desde la carpeta `pedidos-api`.

## Paso 1 · Preparar el repositorio (lo haces tú en PowerShell, no el agente)

Desde la carpeta `Kit_alumnos_Backend_S2`. Usa **una** de las dos primeras líneas: la primera si
tienes tu pedidos-api de la sesión 1 en `Kit_alumnos_Backend_S1`; la segunda si no lo terminaste.

```powershell
Copy-Item -Recurse ..\Kit_alumnos_Backend_S1\pedidos-api .\pedidos-api
Copy-Item -Recurse .\distriandes\pedidos-api-s1-fin .\pedidos-api
cd pedidos-api ; Remove-Item -Recurse -Force .venv -ErrorAction SilentlyContinue
Copy-Item -Force ..\distriandes\specs\*.md .\specs\
Copy-Item ..\distriandes\data\*.json .\data\
uv sync ; uv run python -m pytest -q
git add specs data ; git commit -m "chore: specs y datos de la sesión 2"
claude
```

## P1 · Crear la skill /hu-a-tests

```text
Crea la skill .claude/skills/hu-a-tests/SKILL.md. Su descripción: convierte los criterios
Gherkin de una historia en tests de pytest, uno por criterio, antes de escribir el código; se usa
con /hu-a-tests seguido del ID de la historia. El cuerpo recibe el ID en $ARGUMENTS y pide:
1) buscar la historia en specs/ y listar sus criterios CA-xx.y (si no la encuentra, preguntar);
2) un test por criterio, llamado test_ca_xx_y_<resumen>, con docstring que empiece con el ID,
   usando el fixture cliente y los valores exactos del criterio; parametrize si el criterio trae
   varios ejemplos; una segunda consulta si el criterio dice que algo "no cambia";
3) no escribir código de la aplicación;
4) correr los tests y confirmar que fallan por la razón correcta (404 o 405), no por un error
   de sintaxis o de import;
5) responder con una tabla: criterio, test, estado. Si un criterio es ambiguo, decirlo.
```

## P2 · Actualizar el CLAUDE.md

```text
Actualiza el CLAUDE.md sin pasar de 40 líneas:
1) enlaza también specs/03-historias-sesion2.md;
2) en "Cómo trabajamos": para cada HU, primero /hu-a-tests HU-xx (tests en rojo), luego plan
   en modo plan y después código; los tests de criterios no se editan para que pasen;
3) termina cada tarea con /verificar.
No cambies nada más.
```

## P3 · Tests en rojo (después de reiniciar el agente)

```text
/hu-a-tests HU-03
```

```text
/hu-a-tests HU-04
```

Luego, en PowerShell (otra terminal):

```powershell
git add tests ; git commit -m "test: HU-03 y HU-04 desde sus criterios (en rojo)"
```

## P4 · Planificar HU-03 y HU-04 (en modo plan)

```text
Planifica la HU-03 y la HU-04 de @specs/03-historias-sesion2.md para que pasen los tests que ya
escribimos, sin modificarlos. Respeta el CLAUDE.md: modelos y errores de dominio en
app/domain, un StockRepository como Protocol con su versión en memoria que lee
data/almacenes.json y data/stock_seed.json, un StockService con las reglas y routers que solo
traducen errores (404, 409 y 422). Las reservas cambian datos: propón cómo aislar el estado
entre tests con app.dependency_overrides en tests/conftest.py. Muestra los archivos por capa y
espera mi aprobación.
```

## P5 · Ejecutar y comprobar que los tests no cambiaron

```text
Ejecuta el plan aprobado. Al terminar corre la suite completa y ruff, y muéstrame
git diff --stat HEAD -- tests/test_stock.py tests/test_reservas.py (debe salir vacío).
```

## P6 · Repositorio SQLite detrás del mismo Protocol (en modo plan)

```text
Agrega StockRepositorySQLite con sqlite3 de la librería estándar, detrás del mismo Protocol:
crea las tablas si no existen en var/pedidos.db y, si están vacías, las llena desde los JSON.
La variable de entorno PEDIDOS_ALMACENAMIENTO (memoria por defecto, o sqlite) decide cuál se
usa, solo en app/api/dependencias.py. Escribe tests de contrato en
tests/contrato/test_stock_repository.py parametrizados para las dos versiones, y uno que pruebe
que en SQLite una reserva sigue ahí al abrir de nuevo la base. var/ va al .gitignore. El
servicio no debe cambiar. Muestra el plan y espera mi aprobación.
```

## P7 · Revisar y guardar

```text
Usa el subagente revisor sobre la HU-03 y la HU-04. Luego corre /verificar, muéstrame
git diff --stat y propón un mensaje de commit en español con el formato de las convenciones.
```

```powershell
git tag s2-taller ; git log --oneline --decorate -5
```
