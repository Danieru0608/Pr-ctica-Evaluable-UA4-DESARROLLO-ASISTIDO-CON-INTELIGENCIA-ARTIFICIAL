# Informe de la práctica

Nombre: Daniel Cañete López   Fecha: 08/12/2026

## 1. Tests generados (CE a/c)
- Nº de tests creados: 22
- Tests que fallan sobre el código original: 3 (`test_media_lista_vacia_lanza_value_error`, `test_califica_devuelve_calificacion_segun_especificacion[5-Suficiente]` y `test_buscar_alumno_no_permite_inyeccion_sql`)
- Casos límite que cubren: Listas vacías en `media([])`, valores frontera exactos y decimales próximos en los rangos de calificación (`0`, `4.99`, `5`, `5.99`, `6`, `6.99`, `7`, `8.99`, `9`, `10`) e intentos de inyección SQL en la búsqueda de alumnos (`"Ana' OR '1'='1"`).

## 2. Errores y vulnerabilidades encontrados (CE b)

| Nº | Dónde (archivo y función) | Qué pasa | Cómo lo detecté (test, revisión) | Corrección |
|----|---------------------------|----------|----------------------------------|------------|
| 1  | `notas.py`, función `media` (línea 10) | Al pasar una lista vacía lanza `ZeroDivisionError` en lugar de `ValueError`. | Test (`test_media_lista_vacia_lanza_value_error`) y revisión con OpenCode. | Validar `if not notas: raise ValueError(...)` antes de realizar la división. |
| 2  | `notas.py`, función `califica` (línea 28) | El valor límite `5` devuelve `"Insuficiente"` en lugar de `"Suficiente"` por usar `nota > 5`. | Test (`test_califica_devuelve_calificacion_segun_especificacion[5-Suficiente]`) y revisión con OpenCode. | Cambiar la condición a `if nota >= 5:` para incluir el límite inferior. |
| 3  | `notas.py`, función `buscar_alumno` (líneas 48-49) | Vulnerabilidad de inyección SQL al concatenar directamente la variable `nombre` en la consulta mediante f-string. | Test (`test_buscar_alumno_no_permite_inyeccion_sql`) y revisión con OpenCode. | Sustituir la concatenación por una consulta parametrizada (`WHERE nombre = ?` con `(nombre,)`). 

## 3. Automatización (CE c)
- Comando(s) creado(s) en `.opencode/commands/`: `.opencode/commands/tests.md` y `.opencode/commands/seguridad.md`
- Qué hace cada uno:
  - `/tests <archivo>`: Ejecuta el agente `build` para leer el archivo indicado y la especificación en `README.md`, generar automáticamente una batería de tests con `pytest` (usando `parametrize`, casos límite y errores) en `tests/` sin modificar el código original, ejecutar `pytest -q` y resumir los tests que fallan.
  - `/seguridad <archivo>`: Ejecuta el agente `plan` (modo solo lectura) para auditar el archivo indicado comparándolo con `README.md` y devolver la línea exacta, el riesgo y la corrección propuesta para cada fallo o vulnerabilidad detectada sin editar ningún fichero.

## 4. Comparación (CE d)
Comparo (modelos o prompts): A = Prompt estructurado de cinco ejes (`tests/test_notas.py`)  B = Prompt vago «hazme tests de notas.py» (`tests/test_b.py`)

| Criterio                  | A  | B | Observaciones |
|---------------------------|----|---|---------------|
| Nº de tests               | 22 | 5 | A parametriza todos los rangos y casos límite; B solo prueba un  caso básico por función. |
| ¿Pasan todos?             | Sí | Sí | Ambos conjuntos pasan al 100% sobre el código corregido (`notas.py`). |
| Mutantes detectados (de 3)| 3  | 0 | A mata M1, M2 y M3 al comprobar los límites exactos (`7`, `9`) y el redondeo a 2 decimales; en B sobreviven los 3. |
| Tiempo de revisión (min)  | 3  | 1 | B es más rápido de leer por tener solo 5 tests, pero deja sin cubrir los requisitos críticos de la especificación. |

Conclusión (2-3 líneas): Un prompt estructurado y orientado a casos límite genera una batería de pruebas mucho más exhaustiva capaz de detectar los tres errores introducidos por mutación. En cambio, un prompt genérico solo cubre caminos felices básicos y deja pasar fallos funcionales graves aunque todos sus tests figuren en verde.
