import pytest
from werkzeug.security import check_password_hash

from app.interfaces.api.main import create_app


@pytest.fixture
def api_client(tmp_path):
    app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(tmp_path / "iuse-test.sqlite3"),
        }
    )
    return app.test_client()


def cadastrar_doador(client, email="doador@example.com"):
    response = client.post(
        "/doadores",
        json={"nome": "Ana Souza", "email": email, "senha": "senha-segura"},
    )
    assert response.status_code == 201
    return response.get_json()["id"]


def cadastrar_ponto(client):
    response = client.post(
        "/pontos-de-coleta",
        json={
            "nome_do_local": "Escola Central",
            "endereco": "Rua das Flores, 10",
            "cidade": "Juazeiro do Norte",
            "estado": "CE",
            "cep": "63000-000",
            "latitude": -7.2131,
            "longitude": -39.3153,
        },
    )
    assert response.status_code == 201
    return response.get_json()["endereco_id"]


def cadastrar_item(client, doador_id, ponto_id):
    return client.post(
        "/itens",
        json={
            "nome": "Caderno 10 matérias",
            "tipo": "caderno",
            "descricao": "Caderno em bom estado",
            "estado_conservacao": "bom estado",
            "id_ponto_coleta": ponto_id,
            "id_doador": doador_id,
            "quantidade_total": 3,
            "quantidade_disponivel": 2,
            "limite_por_beneficiario": 1,
        },
    )


def test_ciclo_crud_item_persiste_e_respeita_referencias(api_client, tmp_path):
    doador_id = cadastrar_doador(api_client)
    ponto_id = cadastrar_ponto(api_client)

    criado = cadastrar_item(api_client, doador_id, ponto_id)
    assert criado.status_code == 201
    item = criado.get_json()
    assert item["quantidade_total"] == 3
    assert item["quantidade_disponivel"] == 2
    assert item["disponibilidade"] == "disponivel"

    item_id = item["id"]
    assert api_client.get("/itens").get_json() == [item]
    assert api_client.get(f"/itens/{item_id}").get_json() == item

    atualizado = api_client.put(
        f"/itens/{item_id}",
        json={
            "nome": "Caderno atualizado",
            "tipo": "caderno",
            "descricao": "Caderno revisado",
            "estado_conservacao": "estado regular",
            "disponibilidade": "indisponivel",
            "id_ponto_coleta": ponto_id,
        },
    )
    assert atualizado.status_code == 200
    assert atualizado.get_json()["disponibilidade"] == "indisponivel"
    assert atualizado.get_json()["quantidade_total"] == 3
    assert atualizado.get_json()["id_doador"] == doador_id

    database_path = str(tmp_path / "iuse-test.sqlite3")
    reopened = create_app({"TESTING": True, "DATABASE": database_path})
    assert reopened.test_client().get(f"/itens/{item_id}").status_code == 200

    assert api_client.delete(f"/itens/{item_id}").status_code == 204
    assert api_client.get(f"/itens/{item_id}").status_code == 404


def test_rejeita_json_invalido_e_campos_ausentes(api_client):
    sem_json = api_client.post("/itens", data="nao-json")
    assert sem_json.status_code == 400

    sem_campo = api_client.post("/itens", json={"nome": "Caderno"})
    assert sem_campo.status_code == 400
    assert sem_campo.get_json()["mensagem"] == "Campo obrigatório: tipo"


def test_rejeita_referencias_inexistentes_e_dados_invalidos(api_client):
    resposta = cadastrar_item(
        api_client,
        "550e8400-e29b-41d4-a716-446655440000",
        1,
    )
    assert resposta.status_code == 400
    assert "Doador" in resposta.get_json()["mensagem"]

    doador_id = cadastrar_doador(api_client)
    resposta = cadastrar_item(api_client, doador_id, 1)
    assert resposta.status_code == 400
    assert "Ponto de coleta" in resposta.get_json()["mensagem"]

    ponto_id = cadastrar_ponto(api_client)
    resposta = cadastrar_item(api_client, doador_id, ponto_id)
    item_payload = resposta.get_json()
    resposta = api_client.put(
        f"/itens/{item_payload['id']}",
        json={
            "nome": "Caderno",
            "tipo": "caderno",
            "descricao": "Caderno",
            "estado_conservacao": "bom estado",
            "disponibilidade": "disponivel",
            "id_ponto_coleta": ponto_id,
            "quantidade_total": 1,
            "quantidade_disponivel": 2,
        },
    )
    assert resposta.status_code == 400


def test_email_unico_e_cadastro_de_beneficiario(api_client):
    doador = api_client.post(
        "/doadores",
        json={
            "nome": "Ana Souza",
            "email": "doador@example.com",
            "senha": "senha-segura",
        },
    )
    assert "senha" not in doador.get_json()
    assert "senha_hash" not in doador.get_json()
    from app.infrastructure.database import get_db

    with api_client.application.app_context():
        senha_hash = get_db().execute(
            "SELECT senha_hash FROM usuario WHERE usuario_id = ?",
            (doador.get_json()["id"],),
        ).fetchone()["senha_hash"]
    assert check_password_hash(senha_hash, "senha-segura")

    duplicado = api_client.post(
        "/beneficiarios",
        json={
            "nome": "Outra pessoa",
            "email": "doador@example.com",
            "senha": "senha-segura",
        },
    )
    assert duplicado.status_code == 409

    beneficiario = api_client.post(
        "/beneficiarios",
        json={
            "nome": "João Silva",
            "email": "joao@example.com",
            "senha": "senha-segura",
        },
    )
    assert beneficiario.status_code == 201
    assert beneficiario.get_json()["tipo"] == "beneficiario"
    assert "João Silva" in beneficiario.get_data(as_text=True)


def test_health_e_lista_de_pontos_de_coleta(api_client):
    assert api_client.get("/").status_code == 200
    assert api_client.get("/pontos-de-coleta").get_json() == []
    cadastrar_ponto(api_client)
    assert len(api_client.get("/pontos-de-coleta").get_json()) == 1


def test_documentacao_flasgger_expoe_rotas_principais(api_client):
    assert api_client.get("/apidocs/").status_code == 200

    spec = api_client.get("/apispec_1.json").get_json()
    assert "/itens" in spec["paths"]
    assert "/itens/{item_id}" in spec["paths"]
    assert "/doadores" in spec["paths"]


def test_sqlite_schema_contem_entidades_do_der(api_client):
    from app.infrastructure.database import get_db

    with api_client.application.app_context():
        tables = {
            row["name"]
            for row in get_db().execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }

    assert {
        "usuario",
        "doador",
        "beneficiario",
        "item",
        "imagem",
        "ponto_de_coleta",
        "reserva",
        "entrega",
        "retirada",
        "avaliacao",
        "impacto",
    }.issubset(tables)
