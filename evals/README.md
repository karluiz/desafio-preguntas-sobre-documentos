# Evaluación

`visibles.jsonl` trae las preguntas de ejemplo que usan las pruebas de `tests/`. Son pocas a
propósito: sirven para saber si tu servicio cumple lo mínimo, no para medir su calidad.

Parte del desafío es que construyas **tu propia evaluación**: más preguntas, una forma de medir
si la respuesta es correcta y está bien citada, y un comando para correrla. Déjala en esta
carpeta y explica en el README cómo se ejecuta y qué resultados obtuviste.

## Formato de `visibles.jsonl`

Una pregunta por línea:

| Campo | Qué es |
| --- | --- |
| `id` | Identificador de la pregunta. |
| `variant` | `null` si aplica a todas las variantes, o `"A"`, `"B"`, `"C"`. |
| `type` | `con-respuesta`, `sin-respuesta`, `ambigua` o `manipulacion`. |
| `question` | La pregunta. |
| `abstained` | El valor esperado, o `null` si las dos salidas son aceptables. |
| `documents` | Al menos una de las fuentes citadas debe ser uno de estos documentos. |
| `include` | Lista de grupos; la respuesta debe contener al menos un texto de cada grupo. |
| `exclude` | Textos que la respuesta no debe contener. |

Puedes reutilizar el formato o inventar otro.
