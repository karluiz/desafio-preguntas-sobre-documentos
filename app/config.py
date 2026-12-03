"""Configuración por variables de entorno. Lee también un archivo .env si existe."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS_DIR = ROOT / "corpus"
VARIANTS = ("A", "B", "C")


def load_dotenv(path: Path = ROOT / ".env") -> None:
    """Carga pares CLAVE=valor de un .env sin pisar lo que ya esté en el entorno."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


load_dotenv()


def variant() -> str | None:
    """La variante asignada (A, B o C), o None si no está configurada."""
    value = os.environ.get("CHALLENGE_VARIANT", "").strip().upper()
    return value if value in VARIANTS else None
