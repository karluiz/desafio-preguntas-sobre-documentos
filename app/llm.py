"""Cliente mínimo del modelo de lenguaje (API compatible con chat/completions).

Puedes usarlo tal cual, cambiarlo o reemplazarlo por la librería que prefieras.
La clave siempre sale del entorno: no la escribas en el código ni la registres en logs.
"""

import os

import httpx


class LLMError(RuntimeError):
    """El modelo no está configurado o no respondió."""


def complete(messages: list[dict[str, str]], *, temperature: float = 0.0, max_tokens: int = 800, timeout: float = 60.0) -> str:
    """Envía `messages` ([{role, content}, …]) y devuelve el texto de la respuesta."""
    base_url = os.environ.get("LLM_BASE_URL", "").rstrip("/")
    api_key = os.environ.get("LLM_API_KEY", "")
    model = os.environ.get("LLM_MODEL", "")
    if not base_url or not api_key or not model:
        raise LLMError("Falta LLM_BASE_URL, LLM_API_KEY o LLM_MODEL. Revisa tu .env.")

    if os.environ.get("LLM_AUTH", "bearer").strip().lower() == "api-key":
        headers = {"api-key": api_key}
    else:
        headers = {"Authorization": f"Bearer {api_key}"}

    try:
        response = httpx.post(
            f"{base_url}/chat/completions",
            headers=headers,
            json={"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens},
            timeout=timeout,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"] or ""
    except (httpx.HTTPError, KeyError, IndexError, ValueError) as error:
        # Solo el tipo de error: el detalle puede traer datos de la petición.
        raise LLMError(f"El modelo no respondió ({type(error).__name__}).") from error
