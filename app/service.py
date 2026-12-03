"""Aquí va tu solución.

`answer_question` recibe la pregunta y devuelve la respuesta con sus fuentes. El punto de partida
se abstiene siempre: cumple el contrato, pero no responde nada. Tu trabajo es reemplazarlo.

Tienes a mano:
  - `app.corpus.load_documents()`: los documentos de tu variante.
  - `app.llm.complete(messages)`: el modelo de lenguaje.

Organiza el código como te parezca mejor: puedes crear módulos, cambiar estos o no usarlos.
"""

from app.schemas import AskResponse


def answer_question(question: str) -> AskResponse:
    # TODO: recuperar pasajes relevantes, generar la respuesta y citar las fuentes.
    return AskResponse(
        answer="Todavía no sé responder preguntas.",
        sources=[],
        abstained=True,
    )
