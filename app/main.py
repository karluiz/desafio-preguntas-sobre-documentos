"""Servicio HTTP. El contrato de `POST /ask` es fijo; lo demás es tuyo."""

from fastapi import FastAPI

from app.schemas import AskRequest, AskResponse
from app.service import answer_question

app = FastAPI(title="Preguntas sobre documentos")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest) -> AskResponse:
    return answer_question(request.question)
