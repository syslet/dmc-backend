# Plantilla del caso libre (proyecto final del módulo)

Su grupo elige un negocio real que conozca (su empresa, un cliente, un emprendimiento). El
backend crece en las 5 sesiones y es la evaluación final del módulo.

## 1. Visión (specs/00-vision.md)

- Nombre del negocio y a qué se dedica (2 líneas).
- 3 dolores concretos, con un número si lo tienen (por ejemplo, "el 10 % de los pedidos ...").
- Qué API construimos y quién la usará.
- Entidades del dominio (de 3 a 5), con sus atributos clave y formatos (códigos, montos).

## 2. Historias (specs/02-historias.md)

Dos historias para empezar. Cada una con:

- "Como ... quiero ... para ...".
- Endpoint y método.
- Reglas de negocio numeradas (RN-01.1, RN-01.2 ...).
- Contrato JSON de entrada y de salida.
- Entre 3 y 5 criterios en Gherkin con IDs (CA-01.1 ...), incluido al menos un caso de error.

## 3. Condiciones

- Debe tener al menos una regla con cálculo o validación (no solo leer y devolver datos).
- Nada de datos personales reales: inventen nombres y documentos.
- Mismo stack y convenciones que pedidos-api (copien specs/01-convenciones.md y ajústenlo).

## Avance por sesión

| Sesión | Lo que agrega el grupo al caso libre |
|---|---|
| 1 | Visión, 2 historias, CLAUDE.md, harness y endpoint de salud |
| 2 | Las 2 historias implementadas desde sus criterios (spec → tests → código) |
| 3 | Una regla que cambia según el tipo de cliente o producto, con un patrón (Strategy) e inyección de dependencias |
| 4 | Informe de deuda técnica del propio código y un refactor con tests de caracterización |
| 5 | Limpieza, documentación viva (README, ADR, OpenAPI) y presentación final |
