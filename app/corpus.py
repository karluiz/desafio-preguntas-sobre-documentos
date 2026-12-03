"""Lectura del corpus. Todos reciben `corpus/comun`; cada variante suma su propia carpeta."""

from dataclasses import dataclass
from pathlib import Path

from app.config import CORPUS_DIR, variant


@dataclass(frozen=True)
class Document:
    #: Ruta relativa a `corpus/`, por ejemplo "comun/tarifas.md". Es el identificador que
    #: va en `sources[].document`.
    id: str
    text: str


def corpus_folders(selected: str | None = None) -> list[Path]:
    selected = selected or variant()
    folders = [CORPUS_DIR / "comun"]
    if selected:
        folders.append(CORPUS_DIR / f"variante-{selected.lower()}")
    return folders


def load_documents(selected: str | None = None) -> list[Document]:
    """Devuelve los documentos de tu corpus, en orden estable."""
    documents: list[Document] = []
    for folder in corpus_folders(selected):
        for path in sorted(folder.glob("*.md")):
            documents.append(Document(id=path.relative_to(CORPUS_DIR).as_posix(), text=path.read_text(encoding="utf-8")))
    return documents
