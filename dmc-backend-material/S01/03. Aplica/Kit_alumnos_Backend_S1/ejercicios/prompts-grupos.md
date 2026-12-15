# Prompts de los ejercicios en grupo

Quien maneja la IA comparte pantalla y pega estos prompts. Cambien la letra del caso por la
de su sala.

## G2 · Implementar la historia de su caso

Antes de empezar, copien el harness que armaron en pedidos-api (desde la carpeta del caso):

```powershell
Copy-Item -Recurse ..\..\pedidos-api\.claude .\
```

G2.1 · CLAUDE.md del caso

```text
Lee specs/00-vision.md, specs/01-convenciones.md y specs/02-historia.md. Escribe un CLAUDE.md
de 30 líneas o menos para este repositorio con: comandos, la regla de capas como innegociable,
cómo trabajamos (plan primero, un test por criterio con su ID en el docstring, no cambiar
tests para que pasen) y una sección "Nunca" (editar specs/ o data/, git push, leer .env).
Enlaza las specs con @ en vez de copiarlas.
```

G2.2 · Plan (en modo plan)

```text
Planifica la historia de specs/02-historia.md respetando el CLAUDE.md: lista los archivos por
capa (domain, repositories, services, api) y un test por criterio de aceptación con su ID.
No escribas código hasta que apruebe el plan.
```

G2.3 · Ejecutar y verificar

```text
Ejecuta el plan aprobado y termina con /verificar.
```

## G3 · Cambio de alcance

Primero una persona del grupo (no el agente) copia el archivo del cambio a `specs/`.

```text
Lee specs/03-cambio-de-alcance.md. Antes de tocar código, dime qué reglas y qué tests cambian,
incluido cualquier test que quede obsoleto porque la spec cambió. Espera mi aprobación,
implementa el cambio y termina con /verificar.
```

## G4 · Caso libre (en un proyecto de claude.ai o en el agente)

```text
Somos un equipo que construirá el backend de: [describan su negocio en 2 o 3 líneas].
Con la plantilla plantilla-caso-libre.md, escribe specs/00-vision.md con los dolores del
negocio y las entidades, y specs/02-historias.md con 2 historias de usuario. Cada historia
lleva reglas de negocio numeradas, el contrato JSON y entre 3 y 5 criterios en Gherkin con
IDs. Usa como modelo de formato las specs de DistriAndes. Pregúntanos lo que no sepas en vez
de inventarlo.
```
