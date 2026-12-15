import os
import sqlite3
from pathlib import Path

from flasgger import Swagger
from flask import Blueprint, Flask, abort, jsonify, request
from flask.json.provider import DefaultJSONProvider

from app.infrastructure import item_repository, profile_repository
from app.infrastructure.database import register_database
from app.services import api_service


class IUseJSONProvider(DefaultJSONProvider):
    ensure_ascii: bool = False


class IUseFlask(Flask):
    json_provider_class = IUseJSONProvider


api = Blueprint("api", __name__)


@api.get("/")
def raiz():
    """Verifica se a API está disponível.
    ---
    tags:
      - Geral
    responses:
      200:
        description: API em funcionamento.
    """
    return jsonify({"mensagem": "iUse API no ar"}), 200


@api.post("/doadores")
def criar_doador():
    """Cadastra um usuário com perfil de doador.
    ---
    tags:
      - Usuários
    parameters:
      - in: body
        name: corpo
        required: true
        schema:
          type: object
          required: [nome, email, senha]
          properties:
            nome:
              type: string
              example: Ana Souza
            email:
              type: string
              example: ana@example.com
            senha:
              type: string
              example: senha-segura
    responses:
      201:
        description: Doador cadastrado.
      400:
        description: Dados inválidos.
      409:
        description: E-mail já cadastrado.
    """
    perfil = api_service.criar_perfil("doador", _json_body())
    return jsonify(perfil), 201


@api.post("/beneficiarios")
def criar_beneficiario():
    """Cadastra um usuário com perfil de beneficiário.
    ---
    tags:
      - Usuários
    parameters:
      - in: body
        name: corpo
        required: true
        schema:
          type: object
          required: [nome, email, senha]
          properties:
            nome:
              type: string
            email:
              type: string
            senha:
              type: string
    responses:
      201:
        description: Beneficiário cadastrado.
      400:
        description: Dados inválidos.
      409:
        description: E-mail já cadastrado.
    """
    perfil = api_service.criar_perfil("beneficiario", _json_body())
    return jsonify(perfil), 201


@api.get("/pontos-de-coleta")
def listar_pontos_de_coleta():
    """Lista pontos de coleta ativos.
    ---
    tags:
      - Pontos de coleta
    responses:
      200:
        description: Lista de pontos de coleta.
    """
    return jsonify(profile_repository.listar_pontos_de_coleta()), 200


@api.post("/pontos-de-coleta")
def criar_ponto_de_coleta():
    """Cadastra um ponto de coleta.
    ---
    tags:
      - Pontos de coleta
    parameters:
      - in: body
        name: corpo
        required: true
        schema:
          type: object
          required: [nome_do_local, endereco, cidade, estado, cep, latitude, longitude]
          properties:
            nome_do_local:
              type: string
              example: Escola Municipal Central
            endereco:
              type: string
              example: Rua das Flores, 10
            cidade:
              type: string
              example: Juazeiro do Norte
            estado:
              type: string
              example: CE
            cep:
              type: string
              example: "63000-000"
            latitude:
              type: number
              example: -7.2131
            longitude:
              type: number
              example: -39.3153
    responses:
      201:
        description: Ponto de coleta cadastrado.
      400:
        description: Dados inválidos.
    """
    ponto = api_service.criar_ponto_de_coleta(_json_body())
    return jsonify(ponto), 201


@api.get("/itens")
def listar_itens():
    """Lista os itens cadastrados.
    ---
    tags:
      - Itens
    responses:
      200:
        description: Lista de itens; vazia quando não há registros.
    """
    return jsonify(item_repository.listar_itens()), 200


@api.post("/itens")
def criar_item():
    """Cadastra um item doado.
    ---
    tags:
      - Itens
    parameters:
      - in: body
        name: corpo
        required: true
        schema:
          type: object
          required: [nome, tipo, descricao, estado_conservacao, id_ponto_coleta, id_doador]
          properties:
            nome:
              type: string
              example: Caderno 10 matérias
            tipo:
              type: string
              example: caderno
            descricao:
              type: string
              example: Caderno em bom estado
            estado_conservacao:
              type: string
              example: bom estado
            id_ponto_coleta:
              type: integer
              example: 1
            id_doador:
              type: string
              example: 550e8400-e29b-41d4-a716-446655440000
            quantidade_total:
              type: integer
              example: 1
            quantidade_disponivel:
              type: integer
              example: 1
            limite_por_beneficiario:
              type: integer
              example: 1
    responses:
      201:
        description: Item cadastrado.
      400:
        description: Dados inválidos ou referências inexistentes.
    """
    item = api_service.criar_item(_json_body())
    return jsonify(item), 201


@api.get("/itens/<item_id>")
def buscar_item(item_id):
    """Busca um item pelo identificador.
    ---
    tags:
      - Itens
    parameters:
      - in: path
        name: item_id
        type: string
        required: true
    responses:
      200:
        description: Item encontrado.
      404:
        description: Item não encontrado.
    """
    item = item_repository.obter_item(item_id)
    if item is None:
        abort(404)
    return jsonify(item), 200


@api.put("/itens/<item_id>")
def atualizar_item(item_id):
    """Substitui os dados editáveis de um item.
    ---
    tags:
      - Itens
    parameters:
      - in: path
        name: item_id
        type: string
        required: true
      - in: body
        name: corpo
        required: true
        schema:
          type: object
          required: [nome, tipo, descricao, estado_conservacao, disponibilidade, id_ponto_coleta]
          properties:
            nome:
              type: string
            tipo:
              type: string
            descricao:
              type: string
            estado_conservacao:
              type: string
            disponibilidade:
              type: string
              enum: [disponivel, indisponivel]
            id_ponto_coleta:
              type: integer
            quantidade_total:
              type: integer
            quantidade_disponivel:
              type: integer
            limite_por_beneficiario:
              type: integer
    responses:
      200:
        description: Item atualizado.
      400:
        description: Dados inválidos.
      404:
        description: Item não encontrado.
    """
    item = api_service.atualizar_item(item_id, _json_body())
    if item is None:
        abort(404)
    return jsonify(item), 200


@api.delete("/itens/<item_id>")
def remover_item(item_id):
    """Remove um item pelo identificador.
    ---
    tags:
      - Itens
    parameters:
      - in: path
        name: item_id
        type: string
        required: true
    responses:
      204:
        description: Item removido sem conteúdo na resposta.
      404:
        description: Item não encontrado.
    """
    if not item_repository.remover_item(item_id):
        abort(404)
    return "", 204


def _json_body():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        raise ValueError("Envie os dados em formato de objeto JSON.")
    return payload


def create_app(test_config=None):
    app = IUseFlask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        DATABASE=os.environ.get(
            "IUSE_DATABASE_PATH",
            str(Path(app.instance_path) / "iuse.sqlite3"),
        ),
    )
    if test_config:
        app.config.update(test_config)

    register_database(app)
    app.register_blueprint(api)

    @app.errorhandler(ValueError)
    def erro_de_validacao(error):
        return jsonify({"mensagem": str(error)}), 400

    @app.errorhandler(sqlite3.IntegrityError)
    def conflito_de_integridade(error):
        app.logger.warning("Restrição do banco rejeitou a requisição: %s", error)
        return jsonify({"mensagem": "Conflito de integridade dos dados."}), 409

    @app.errorhandler(404)
    def recurso_nao_encontrado(error):
        return jsonify({"mensagem": "Recurso não encontrado."}), 404

    Swagger(
        app,
        template={
            "info": {
                "title": "iUse API",
                "description": "API para doação e retirada de materiais escolares.",
                "version": "2.0.0",
            }
        },
    )
    return app


app = create_app()
