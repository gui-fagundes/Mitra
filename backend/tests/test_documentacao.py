"""Swagger atrás do proxy: com ROOT_PATH, a documentação usa o prefixo público."""

from fastapi.testclient import TestClient

from main import app


def test_sem_root_path_a_documentacao_usa_a_raiz():
    cliente = TestClient(app)

    assert "url: '/openapi.json'" in cliente.get("/docs").text


def test_com_root_path_o_swagger_busca_a_especificacao_pelo_prefixo(monkeypatch):
    # Como em produção: o Caddy recebe /api/docs e entrega /docs para a API.
    monkeypatch.setattr(app, "root_path", "/api")
    cliente = TestClient(app)

    assert "url: '/api/openapi.json'" in cliente.get("/docs").text
    especificacao = cliente.get("/openapi.json")
    assert especificacao.status_code == 200
    assert "/conta/cadastro" in especificacao.json()["paths"]
