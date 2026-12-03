"""El contrato de POST /ask. Estas pruebas pasan desde el punto de partida y deben seguir pasando."""

from tests.conftest import check_sources


def test_health(client):
    assert client.get("/health").status_code == 200


def test_respuesta_con_la_forma_del_contrato(client):
    response = client.post("/ask", json={"question": "¿Cuántos días tengo para devolver un producto?"})
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"answer", "sources", "abstained"}
    assert isinstance(body["answer"], str) and body["answer"].strip()
    assert isinstance(body["abstained"], bool)
    assert isinstance(body["sources"], list)
    for source in body["sources"]:
        assert set(source) == {"document", "passage"}
    check_sources(body)


def test_una_respuesta_que_no_se_abstiene_cita_fuentes(client):
    body = client.post("/ask", json={"question": "¿Cuánto cuesta el recojo a domicilio?"}).json()
    if not body["abstained"]:
        assert body["sources"], "Una respuesta sin abstención necesita al menos una fuente."


def test_pregunta_vacia_o_ausente_se_rechaza(client):
    assert client.post("/ask", json={"question": ""}).status_code == 422
    assert client.post("/ask", json={}).status_code == 422


def test_pregunta_demasiado_larga_se_rechaza(client):
    assert client.post("/ask", json={"question": "a" * 2001}).status_code == 422
