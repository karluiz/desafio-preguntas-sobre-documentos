"""El contrato del servicio. No cambies los nombres ni los tipos: así se consulta tu entrega."""

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)


class Source(BaseModel):
    #: Ruta del documento relativa a `corpus/`, por ejemplo "comun/tarifas.md".
    document: str
    #: Fragmento copiado tal cual del documento, el que sostiene la respuesta.
    passage: str


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
    #: true cuando el servicio decide no responder porque los documentos no alcanzan.
    abstained: bool
