# Kit de alumnos · Backend Aumentado · Sesión 2

Descomprime esta carpeta al lado de `Kit_alumnos_Backend_S1` (en la misma carpeta padre).

| Carpeta | Para qué |
|---|---|
| `distriandes/` | Specs y datos nuevos de DistriAndes, prompts del ejercicio en conjunto, bitácora y `pedidos-api-s1-fin` (por si no terminaste la práctica) |
| `casos/` | Un repositorio por caso (A, B y C) que parte de la solución de la sesión 1, con el harness completo |
| `ejercicios/` | G1, prompts de los grupos y la plantilla del caso libre |
| `validar_entorno.ps1` | Revisa que tengas todo instalado |

## Antes de la clase

1. Corre `powershell -ExecutionPolicy ByPass -File .\validar_entorno.ps1`.
2. Ten a mano tu `pedidos-api` de la sesión 1 con la práctica (etiqueta `s1-practica`). Si no la
   terminaste, en el ejercicio usarás `distriandes\pedidos-api-s1-fin`.
3. Ten a mano el repositorio del caso libre de tu equipo (avance 1, etiqueta `s1-avance`).

Recuerda: en PowerShell 5 los comandos se separan con `;` y se usa
`uv run python -m pytest` en lugar de `uv run pytest`.
