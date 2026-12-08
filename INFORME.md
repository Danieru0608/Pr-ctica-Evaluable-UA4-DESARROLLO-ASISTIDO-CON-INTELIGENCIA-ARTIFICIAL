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
- Comando(s) creado(s) en `.opencode/commands/`: ____________________
- Qué hace cada uno: ____________________

## 4. Comparación (CE d)
Comparo (modelos o prompts): A = ____________  B = ____________

| Criterio                  | A | B | Observaciones |
|---------------------------|---|---|---------------|
| Nº de tests               |   |   |               |
| ¿Pasan todos?             |   |   |               |
| Mutantes detectados (de 3)|   |   |               |
| Tiempo de revisión (min)  |   |   |               |

Conclusión (2-3 líneas): ____________________
