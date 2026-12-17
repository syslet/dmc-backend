"""Hook PostToolUse: formatea y revisa con ruff cada .py que el agente edita.

Sale con 2 si quedan errores, para que Claude Code le devuelva el mensaje al agente.
"""

import json
import subprocess
import sys

datos = json.load(sys.stdin)
archivo = datos.get("tool_input", {}).get("file_path", "")

if archivo.endswith(".py"):
    ruff = [sys.executable, "-m", "ruff"]
    subprocess.run([*ruff, "format", archivo], capture_output=True)
    resultado = subprocess.run([*ruff, "check", "--fix", archivo], capture_output=True, text=True)
    if resultado.returncode != 0:
        print(f"ruff encontró problemas en {archivo}:", file=sys.stderr)
        print(resultado.stdout + resultado.stderr, file=sys.stderr)
        sys.exit(2)

sys.exit(0)
