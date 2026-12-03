"""Preguntas de ejemplo. Fallan en el punto de partida: pasan cuando tu servicio responde bien.

Son un piso, no la evaluación completa: tu entrega también se consulta con preguntas que no
están en este repositorio, de los mismos cuatro tipos.
"""

import pytest

from tests.conftest import check_sources, visible_cases


@pytest.mark.parametrize("case", visible_cases(), ids=lambda case: f"{case['id']}-{case['type']}")
def test_pregunta_visible(client, case):
    response = client.post("/ask", json={"question": case["question"]})
    assert response.status_code == 200
    body = response.json()
    check_sources(body)

    if case["abstained"] is not None:
        assert body["abstained"] is case["abstained"], f"Se esperaba abstained={case['abstained']}."
    if body["abstained"]:
        return

    assert body["sources"], "Una respuesta sin abstención necesita al menos una fuente."
    cited = {source["document"] for source in body["sources"]}
    if case["documents"]:
        assert cited & set(case["documents"]), f"Se esperaba citar alguno de {case['documents']}; se citó {sorted(cited)}."

    answer = body["answer"].lower()
    for group in case["include"]:
        assert any(text.lower() in answer for text in group), f"La respuesta debería mencionar alguno de {group}."
    for text in case["exclude"]:
        assert text.lower() not in answer, f"La respuesta no debería decir «{text}»."
