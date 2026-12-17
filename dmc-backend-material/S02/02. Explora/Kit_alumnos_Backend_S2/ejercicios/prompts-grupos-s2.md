# Prompts de los ejercicios en grupo · Sesión 2

Quien maneja la IA comparte pantalla y pega estos prompts. Cambien la letra del caso (A, B o C)
por la de su sala.

## G2 · De la historia a los tests, y de los tests al código

El repositorio de su caso parte de la solución de la sesión 1, con el harness completo y la skill
`/hu-a-tests`. Desde `Kit_alumnos_Backend_S2\casos\caso-[a, b o c]-...`:

```powershell
uv sync ; uv run python -m pytest -q
git init ; git add . ; git commit -m "arranque sesion 2"
claude
```

G2.1 · Tests en rojo

```text
/hu-a-tests HU-A2
```

Revisen la tabla con la spec al lado (guardián de la spec). Si un test no coincide con su
criterio, pídanle que lo corrija ahora. Luego, en otra terminal:

```powershell
git add tests ; git commit -m "test: HU-A2 en rojo"
```

G2.2 · Plan (en modo plan)

```text
Planifica la HU-A2 de @specs/04-historia-sesion2.md para que pasen los tests que acabamos de
escribir, sin modificarlos. Respeta el CLAUDE.md: reglas en el servicio, errores de dominio que
el router traduce, y si hay que guardar datos, un método nuevo en el repositorio detrás del
Protocol. Lista los archivos por capa y espera mi aprobación.
```

G2.3 · Ejecutar y verificar

```text
Ejecuta el plan aprobado. Termina con /verificar y muéstrame git diff --stat HEAD -- tests/
(debe salir vacío).
```

## G3 · Cambio de alcance

Primero una persona del grupo (no el agente) copia el archivo del cambio a `specs/`.

```text
Lee @specs/05-cambio-de-alcance-s2.md. Antes de tocar código, dime qué reglas nuevas hay y si
algún test existente queda obsoleto. Luego corre /hu-a-tests con los criterios nuevos
(CA-A2.7 en adelante), confirma que fallan, implementa el cambio y termina con /verificar.
```

## G4 · Caso libre: la primera historia en rojo

Desde el repositorio de su equipo (avance 1). Copien la skill desde su pedidos-api:

```powershell
Copy-Item -Recurse ..\pedidos-api\.claude\skills\hu-a-tests .\.claude\skills\
claude
```

```text
/hu-a-tests HU-01
```

```text
Con los tests de la HU-01 en rojo, planifica su implementación respetando el CLAUDE.md (modo
plan). Lista los archivos por capa. Si la historia cambia datos, propón cómo aislar el estado
entre tests. No escribas código todavía.
```
