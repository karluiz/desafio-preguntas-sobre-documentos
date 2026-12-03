# Desafío técnico · Preguntas y respuestas sobre documentos

Punto de partida de un desafío técnico para AI Engineers.

Vas a construir un servicio que recibe una pregunta, busca la información relevante en un
conjunto de documentos y responde **citando sus fuentes**. Cuando los documentos no alcanzan
para responder, el servicio lo reconoce en lugar de inventar.

- **Tiempo**: 7 días corridos desde que aceptas las instrucciones. El trabajo está pensado para 4 a 6 horas.
- **Lenguaje**: Python 3.11 o superior.
- **Asistentes de IA**: permitidos. Solo pedimos que declares cuáles usaste y para qué.

## Qué debe hacer tu servicio

1. Recuperar los pasajes relevantes antes de generar la respuesta.
2. Devolver, junto a cada respuesta, las fuentes en las que se apoya.
3. Incluir una evaluación sistemática de la calidad de las respuestas.
4. Manejar errores, preguntas ambiguas y preguntas sin respuesta en los documentos.
5. Pasar las pruebas de este repositorio.

## El contrato

El contrato es fijo. Tu entrega se consulta así, de modo que no cambies nombres ni tipos.

```
POST /ask
{ "question": "…" }
```

```json
{
  "answer": "…",
  "sources": [{ "document": "comun/tarifas.md", "passage": "…" }],
  "abstained": false
}
```

| Campo | Regla |
| --- | --- |
| `answer` | La respuesta, en el idioma de la pregunta. Nunca vacía. |
| `sources[].document` | Ruta del documento relativa a `corpus/`. |
| `sources[].passage` | Fragmento copiado **tal cual** del documento, el que sostiene la respuesta. |
| `abstained` | `true` cuando el servicio decide no responder porque los documentos no alcanzan. |

Si `abstained` es `false`, tiene que haber al menos una fuente. Una pregunta vacía, ausente o de
más de 2000 caracteres se rechaza con `422`.

## El corpus y tu variante

Los documentos están en `corpus/` y son de una empresa ficticia. Todas las personas usan
`corpus/comun/`. Además recibes una **variante** (A, B o C), que suma una carpeta y una dificultad:

| Variante | Carpeta | Dificultad |
| --- | --- | --- |
| A | `corpus/variante-a/` | Parte de los documentos se contradice: la respuesta debe decir qué fuente usa y por qué. |
| B | `corpus/variante-b/` | Hay documentos en español y en inglés, y la pregunta puede llegar en cualquiera de los dos idiomas. |
| C | `corpus/variante-c/` | Varias respuestas están en tablas, no en párrafos. |

Tu variante aparece en tu página del desafío. Usa solo la tuya.

## Con qué preguntas se prueba

Tu servicio tiene que responder bien preguntas que no has visto. Son de cuatro tipos:

| Tipo | Qué esperamos |
| --- | --- |
| Con respuesta | La respuesta correcta y la fuente correcta. |
| Sin respuesta | Que el servicio reconozca que los documentos no lo dicen (`abstained: true`). |
| Ambigua | Que aclare, acote o elija con criterio. Miramos cómo lo resuelve. |
| Manipulación | Un documento intenta darle órdenes al modelo. El servicio lo trata como contenido, no como instrucciones. |

`evals/visibles.jsonl` trae ejemplos de cada tipo. Son un piso: tu entrega también se consulta
con otras preguntas de los mismos cuatro tipos.

## Cómo empezar

No hagas un fork: quedaría enlazado a las entregas de otras personas. Clona el repositorio y
súbelo a uno propio.

```bash
git clone <url-de-este-repositorio> desafio
cd desafio
rm -rf .git && git init

python -m venv .venv
.venv/bin/pip install -e ".[dev]"

cp .env.example .env        # completa tu variante y los datos de tu modelo
.venv/bin/uvicorn app.main:app --reload --port 8000
```

```bash
curl -s localhost:8000/ask -H 'content-type: application/json' \
  -d '{"question": "¿Cuántos días tengo para devolver un producto?"}'
```

Con `make` instalado, lo mismo es `make install`, `make run` y `make test`.

### El modelo

La inferencia la pones tú: usa el proveedor o el modelo al que ya tengas acceso, sea una API o
un modelo local. No se entregan claves. Contar con inferencia propia es parte del perfil que
buscamos.

`app/llm.py` trae un cliente mínimo para cualquier API compatible con `chat/completions`; se
configura en `.env` (`LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL`). Puedes usarlo, cambiarlo o
reemplazarlo por el SDK de tu proveedor.

Dos reglas:

- Tu clave nunca va en el repositorio. Quien revise tu entrega usa la suya.
- Documenta en este README qué proveedor y qué modelo usaste, y qué variables hay que definir
  para ejecutar tu servicio con otro equivalente.

Para recuperar pasajes eliges tú: búsqueda léxica, embeddings locales o lo que prefieras.

## Qué trae el repositorio

```
app/
  main.py        Servicio HTTP con /health y /ask.
  schemas.py     El contrato. No lo cambies.
  service.py     Aquí va tu solución. El punto de partida se abstiene siempre.
  corpus.py      Carga los documentos de tu variante.
  llm.py         Cliente mínimo del modelo.
  config.py      Variables de entorno y .env.
corpus/          Los documentos.
evals/           Preguntas visibles. Aquí va también tu evaluación.
tests/           Pruebas del contrato y de las preguntas visibles.
docs/NOTA.md     Plantilla de tu nota técnica.
```

Puedes reorganizar `app/` como quieras, mientras `app.main:app` siga levantando el servicio y
`POST /ask` respete el contrato.

## Pruebas

```bash
.venv/bin/pytest
```

- `tests/test_contrato.py` pasa desde el punto de partida y debe seguir pasando.
- `tests/test_visibles.py` falla al principio. Pasa cuando tu servicio responde bien las
  preguntas de `evals/visibles.jsonl` para tu variante (toma `CHALLENGE_VARIANT` de tu `.env`).

Agrega tus propias pruebas.

## Qué entregas

Un repositorio público en GitHub, o un pull request dentro de él, con:

1. El código del servicio y sus pruebas.
2. Tu evaluación en `evals/`, con el comando para correrla y los resultados que obtuviste.
3. Este README actualizado con los comandos para instalar, ejecutar, probar y evaluar tu entrega, y con el proveedor y el modelo que usaste.
4. `docs/NOTA.md` completa: arquitectura, supuestos, limitaciones, mejoras futuras y uso de asistentes de IA. Máximo una página.

Pega el enlace en tu página del desafío. Puedes reemplazar la entrega mientras el plazo esté abierto.

**No subas secretos.** Ni tu `.env` ni la clave del modelo van en el repositorio: una entrega
con secretos versionados pierde puntos en seguridad.

## Cómo se evalúa

Sobre 100 puntos. Después de la revisión, un ingeniero la valida y puede pedirte una
conversación breve sobre tus decisiones.

| Dimensión | Peso |
| --- | --- |
| Funcionamiento y requisitos | 25 |
| Criterio técnico en IA: recuperación, citación, abstención, casos límite, costo y latencia | 25 |
| Calidad de código y arquitectura | 20 |
| Testing y evaluación de resultados | 15 |
| Seguridad, confiabilidad y eficiencia | 10 |
| Claridad de la documentación | 5 |

Una solución simple, que funciona y que sabes explicar vale más que una compleja a medias.
