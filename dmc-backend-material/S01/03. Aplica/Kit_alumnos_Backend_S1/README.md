# Kit de alumnos · Backend Aumentado · Sesión 1

Contenido:

| Carpeta | Para qué |
|---|---|
| `distriandes/` | Specs, datos, prompts y bitácora del caso que construimos juntos (pedidos-api) |
| `casos/` | Un repositorio de arranque por caso para los ejercicios en grupo (A, B y C) |
| `ejercicios/` | Enunciados de G1, prompts de los grupos y la plantilla del caso libre |
| `validar_entorno.ps1` | Revisa que tengas todo instalado antes de la clase |

## Antes de la clase: instalación en Windows

1. Abre **PowerShell** normal (no como administrador).
2. Valida lo que ya tienes:

```powershell
powershell -ExecutionPolicy ByPass -File .\validar_entorno.ps1
```

3. Instala **solo** lo que salga `[FALTA]` (comandos de la documentación oficial de cada herramienta):

| Herramienta | Validar | Instalar |
|---|---|---|
| winget | `winget --version` | Viene en Windows 10 1809+ y 11 (App Installer de Microsoft Store) |
| Git | `git --version` | `winget install --id Git.Git -e --source winget` |
| uv | `uv --version` | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` |
| Python 3.12 | `uv run --no-project python --version` | `uv python install 3.12` (uv también lo descarga solo con `uv sync`) |
| Claude Code | `claude --version` y `claude doctor` | `irm https://claude.ai/install.ps1 \| iex`, luego `claude` para iniciar sesión |
| OpenCode (opcional) | `opencode --version` | Node.js LTS (.msi de nodejs.org) y `npm install -g @opencode/cli` |

Claude Code necesita un plan Pro, Max, Team, Enterprise o una cuenta de Console; el plan gratuito
no lo incluye; si no tienes uno, avisa al docente antes de la clase. No instales el paquete antiguo `opencode-ai`
(versión 1): el `opencode.json` del curso usa el formato de la versión 2.

4. Cierra PowerShell, abre una nueva y vuelve a correr el script hasta que todo salga `[OK]`.

En PowerShell 5 los comandos se separan con `;` (no con `&&`). Usa
`uv run python -m pytest` en lugar de `uv run pytest`: Smart App Control puede bloquear
`pytest.exe` (error 4551).
