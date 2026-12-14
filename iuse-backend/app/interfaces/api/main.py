from flask import Flask, jsonify, request, abort
from flasgger import Swagger

from app.domain.models.Item import Item
from app.domain.enums.tipo_item import TipoItem
from app.domain.enums.estado_conservacao import EstadoConservacao
from app.domain.enums.disponibilidade import Disponibilidade


app = Flask(__name__)
app.json.ensure_ascii = False

TEMPLATE_SWAGGER = {
    "info": {
        "title": "iUse API",
        "description": "API para doação de materiais escolares",
        "version": "1.0.0",
    },
    "definitions": {
        "Item": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "string",
                    "example": "a30061bb-b5b4-43f1-ad7f-448e0a369c73",
                },
                "nome": {"type": "string", "example": "Caderno 10 matérias"},
                "tipo": {"type": "string", "example": "caderno"},
                "descricao": {
                    "type": "string",
                    "example": "Caderno espiral, poucas folhas usadas",
                },
                "estado_conservacao": {
                    "type": "string",
                    "example": "bom estado",
                },
                "disponibilidade": {
                    "type": "string",
                    "example": "disponivel",
                },
                "id_ponto_coleta": {"type": "integer", "example": 1},
                "id_doador": {
                    "type": "string",
                    "example": "550e8400-e29b-41d4-a716-446655440000",
                },
                "criado_em": {
                    "type": "string",
                    "example": "2026-12-13T21:50:00",
                },
            },
        },
        "ItemNovo": {
            "type": "object",
            "required": [
                "nome", "tipo", "descricao",
                "estado_conservacao", "id_ponto_coleta", "id_doador",
            ],
            "properties": {
                "nome": {"type": "string", "example": "Caderno 10 matérias"},
                "tipo": {"type": "string", "example": "caderno"},
                "descricao": {
                    "type": "string",
                    "example": "Caderno espiral, poucas folhas usadas",
                },
                "estado_conservacao": {
                    "type": "string",
                    "example": "bom estado",
                },
                "id_ponto_coleta": {"type": "integer", "example": 1},
                "id_doador": {
                    "type": "string",
                    "example": "550e8400-e29b-41d4-a716-446655440000",
                },
            },
        },
        "ItemAtualizado": {
            "type": "object",
            "required": [
                "nome", "tipo", "descricao", "estado_conservacao",
                "disponibilidade", "id_ponto_coleta",
            ],
            "properties": {
                "nome": {"type": "string", "example": "Caderno 10 matérias"},
                "tipo": {"type": "string", "example": "caderno"},
                "descricao": {
                    "type": "string",
                    "example": "Caderno espiral, poucas folhas usadas",
                },
                "estado_conservacao": {
                    "type": "string",
                    "example": "bom estado",
                },
                "disponibilidade": {
                    "type": "string",
                    "example": "disponivel",
                },
                "id_ponto_coleta": {"type": "integer", "example": 1},
            },
        },
        "Erro": {
            "type": "object",
            "properties": {
                "mensagem": {
                    "type": "string",
                    "example": "Campo obrigatório: id_doador",
                },
            },
        },
    },
}

swagger = Swagger(app, template=TEMPLATE_SWAGGER)


# TRATADORES DE ERRO (respostas para quando algo dá errado)
@app.errorhandler(ValueError)
def erro_de_validacao(erro):
    return jsonify({"mensagem": str(erro)}), 400


@app.errorhandler(404)
def nao_encontrado(erro):
    return jsonify({"mensagem": "Recurso não encontrado"}), 404


# =====ARMAZENAMENTO EM MEMÓRIA (o nosso "banco de dados") =====
itens = {}


# ===== FUNÇÃO AUXILIAR (transforma um Item em dicionário) =====
def item_para_dict(item):
    return {
        "id": item.id,
        "nome": item.nome,
        "tipo": item.tipo.value,
        "descricao": item.descricao,
        "estado_conservacao": item.estado_conservacao.value,
        "disponibilidade": item.disponibilidade.value,
        "id_ponto_coleta": item.id_ponto_coleta,
        "id_doador": item.id_doador,
        "criado_em": item.criado_em.isoformat(),
    }


# ===== ROTAS ===== #
@app.route("/", methods=["GET"])
def raiz():
    """
    Verifica se a API está no ar
    ---
    tags:
      - Geral
    responses:
      200:
        description: A API está funcionando
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: iUse API no ar
    """
    return jsonify({"mensagem": "iUse API no ar"}), 200


@app.route("/itens", methods=["GET"])
def listar_itens():
    """
    Lista todos os itens cadastrados
    ---
    tags:
      - Itens
    responses:
      200:
        description: Lista de itens (vazia se não houver nenhum)
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: string
                example: a30061bb-b5b4-43f1-ad7f-448e0a369c73
              nome:
                type: string
                example: Caderno 10 matérias
              tipo:
                type: string
                example: caderno
              descricao:
                type: string
                example: Caderno espiral, poucas folhas usadas
              estado_conservacao:
                type: string
                example: bom estado
              disponibilidade:
                type: string
                example: disponivel
              id_ponto_coleta:
                type: integer
                example: 1
              id_doador:
                type: string
                example: 550e8400-e29b-41d4-a716-446655440000
              criado_em:
                type: string
                example: "2026-12-13T21:50:00"
    """
    lista = [item_para_dict(item) for item in itens.values()]
    return jsonify(lista), 200


CAMPOS_OBRIGATORIOS = [
    "nome", "tipo", "descricao",
    "estado_conservacao", "id_ponto_coleta", "id_doador",
]


@app.route("/itens", methods=["POST"])
def criar_item():
    """
    Cadastra um novo item
    ---
    tags:
      - Itens
    parameters:
      - name: corpo
        in: body
        required: true
        schema:
          $ref: '#/definitions/ItemNovo'
    responses:
      201:
        description: Item cadastrado
        schema:
          $ref: '#/definitions/Item'
      400:
        description: Dados inválidos (campo faltando ou valor errado)
        schema:
          $ref: '#/definitions/Erro'
    """
    dados = request.get_json(silent=True)
    if not dados:
        raise ValueError("Envie os dados do item em formato JSON")

    for campo in CAMPOS_OBRIGATORIOS:
        if campo not in dados:
            raise ValueError(f"Campo obrigatório: {campo}")

    item = Item(
        nome=dados["nome"],
        categoria=TipoItem(dados["tipo"]),
        descricao=dados["descricao"],
        estado_conservacao=EstadoConservacao(dados["estado_conservacao"]),
        id_ponto_coleta=dados["id_ponto_coleta"],
        id_doador=dados["id_doador"],
    )

    itens[item.id] = item
    return jsonify(item_para_dict(item)), 201


@app.route("/itens/<item_id>", methods=["GET"])
def buscar_item(item_id):
    """
    Busca um item pelo id
    ---
    tags:
      - Itens
    parameters:
      - name: item_id
        in: path
        type: string
        required: true
        description: Id do item (o campo "id", e não o "id_doador")
        example: a30061bb-b5b4-43f1-ad7f-448e0a369c73
    responses:
      200:
        description: Item encontrado
        schema:
          type: object
          properties:
            id:
              type: string
              example: a30061bb-b5b4-43f1-ad7f-448e0a369c73
            nome:
              type: string
              example: Caderno 10 matérias
            tipo:
              type: string
              example: caderno
            descricao:
              type: string
              example: Caderno espiral, poucas folhas usadas
            estado_conservacao:
              type: string
              example: bom estado
            disponibilidade:
              type: string
              example: disponivel
            id_ponto_coleta:
              type: integer
              example: 1
            id_doador:
              type: string
              example: 550e8400-e29b-41d4-a716-446655440000
            criado_em:
              type: string
              example: "2026-12-13T21:50:00"
      404:
        description: Não existe item com esse id
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Recurso não encontrado
    """
    item = itens.get(item_id)
    if item is None:
        abort(404)
    return jsonify(item_para_dict(item)), 200


CAMPOS_ATUALIZAVEIS = [
    "nome", "tipo", "descricao", "estado_conservacao",
    "disponibilidade", "id_ponto_coleta",
]


@app.route("/itens/<item_id>", methods=["PUT"])
def atualizar_item(item_id):
    """
    Atualiza os dados de um item
    ---
    tags:
      - Itens
    parameters:
      - name: item_id
        in: path
        type: string
        required: true
        description: Id do item (o campo "id", e não o "id_doador")
      - name: corpo
        in: body
        required: true
        schema:
          $ref: '#/definitions/ItemAtualizado'
    responses:
      200:
        description: Item atualizado
        schema:
          $ref: '#/definitions/Item'
      400:
        description: Dados inválidos (campo faltando ou valor errado)
        schema:
          $ref: '#/definitions/Erro'
      404:
        description: Não existe item com esse id
        schema:
          $ref: '#/definitions/Erro'
    """
    item_atual = itens.get(item_id)
    if item_atual is None:
        abort(404)

    dados = request.get_json(silent=True)
    if not dados:
        raise ValueError("Envie os dados do item em formato JSON")

    for campo in CAMPOS_ATUALIZAVEIS:
        if campo not in dados:
            raise ValueError(f"Campo obrigatório: {campo}")

    item_novo = Item(
        nome=dados["nome"],
        categoria=TipoItem(dados["tipo"]),
        descricao=dados["descricao"],
        estado_conservacao=EstadoConservacao(dados["estado_conservacao"]),
        id_ponto_coleta=dados["id_ponto_coleta"],
        id_doador=item_atual.id_doador,
        disponibilidade=Disponibilidade(dados["disponibilidade"]),
        id=item_atual.id,
        criado_em=item_atual.criado_em,
    )

    itens[item_novo.id] = item_novo
    return jsonify(item_para_dict(item_novo)), 200


@app.route("/itens/<item_id>", methods=["DELETE"])
def remover_item(item_id):
    """
    Remove um item pelo id
    ---
    tags:
      - Itens
    parameters:
      - name: item_id
        in: path
        type: string
        required: true
        description: Id do item (o campo "id", e não o "id_doador")
        example: a30061bb-b5b4-43f1-ad7f-448e0a369c73
    responses:
      204:
        description: Item removido (a resposta não tem corpo)
      404:
        description: Não existe item com esse id
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Recurso não encontrado
    """
    if item_id not in itens:
        abort(404)

    del itens[item_id]
    return "", 204
