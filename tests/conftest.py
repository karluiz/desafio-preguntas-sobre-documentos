import json
import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.config import CORPUS_DIR, variant
from app.main import app

VISIBLES = Path(__file__).resolve().parent.parent / "evals" / "visibles.jsonl"


@pytest.fixture(scope="session")
def client() -> TestClient:
    return TestClient(app)


def normalize(text: str) -> str:
    """Compara sin distinguir saltos de línea, espacios repetidos ni marcas de cita."""
    return re.sub(r"\s+", " ", re.sub(r"^\s*>\s?", "", text, flags=re.MULTILINE)).strip().lower()


def document_text(document: str) -> str | None:
    """El texto de un documento citado, o None si la ruta no existe dentro del corpus."""
    path = (CORPUS_DIR / document).resolve()
    if CORPUS_DIR.resolve() not in path.parents or not path.is_file():
        return None
    return path.read_text(encoding="utf-8")


def check_sources(body: dict) -> None:
    """Cada fuente existe en el corpus y su pasaje está copiado del documento."""
    for source in body["sources"]:
        text = document_text(source["document"])
        assert text is not None, f"La fuente «{source['document']}» no existe en corpus/."
        assert source["passage"].strip(), "El pasaje de una fuente está vacío."
        assert normalize(source["passage"]) in normalize(text), f"El pasaje citado no aparece en «{source['document']}»."


def visible_cases() -> list[dict]:
    """Las preguntas comunes más las de la variante configurada en CHALLENGE_VARIANT."""
    current = variant()
    cases = [json.loads(line) for line in VISIBLES.read_text(encoding="utf-8").splitlines() if line.strip()]
    return [case for case in cases if case["variant"] in (None, current)]
