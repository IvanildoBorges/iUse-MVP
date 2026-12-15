from datetime import datetime

from app.domain.enums.disponibilidade import Disponibilidade
from app.domain.enums.estado_conservacao import EstadoConservacao
from app.domain.enums.tipo_item import TipoItem
from app.domain.models.Beneficiario import Beneficiario
from app.domain.models.Doador import Doador
from app.domain.models.Item import Item
from app.domain.models.Ponto_de_Coleta import Ponto_de_Coleta
from app.infrastructure import item_repository, profile_repository


ITEM_FIELDS = (
    "nome",
    "tipo",
    "descricao",
    "estado_conservacao",
    "id_ponto_coleta",
    "id_doador",
)
UPDATE_ITEM_FIELDS = (
    "nome",
    "tipo",
    "descricao",
    "estado_conservacao",
    "disponibilidade",
    "id_ponto_coleta",
)
POINT_FIELDS = (
    "nome_do_local",
    "endereco",
    "cidade",
    "estado",
    "cep",
    "latitude",
    "longitude",
)


def criar_perfil(tipo, payload):
    _require_fields(payload, ("nome", "email", "senha"))
    nome = _string(payload, "nome")
    email = _string(payload, "email")
    senha = _string(payload, "senha")
    usuario = Doador(nome, email, senha) if tipo == "doador" else (
        Beneficiario(nome, email, senha)
    )
    return profile_repository.criar_perfil(usuario, tipo)


def criar_ponto_de_coleta(payload):
    _require_fields(payload, POINT_FIELDS)
    latitude = _number(payload, "latitude")
    longitude = _number(payload, "longitude")
    ponto = Ponto_de_Coleta(
        id=1,
        endereco_id=1,
        nome_do_local=_string(payload, "nome_do_local"),
        endereco=_string(payload, "endereco"),
        cidade=_string(payload, "cidade"),
        estado=_string(payload, "estado"),
        cep=_string(payload, "cep"),
        latitude=latitude,
        longitude=longitude,
    )
    return profile_repository.criar_ponto_de_coleta(ponto)


def criar_item(payload):
    _require_fields(payload, ITEM_FIELDS)
    item = _item_from_payload(payload)
    _validate_item_references(item)
    return item_repository.criar_item(item)


def atualizar_item(item_id, payload):
    current = item_repository.obter_item(item_id)
    if current is None:
        return None

    _require_fields(payload, UPDATE_ITEM_FIELDS)
    merged = dict(current)
    merged.update(payload)
    item = _item_from_payload(merged, item_id=item_id, criado_em=current["criado_em"])
    _validate_item_references(item)
    return item_repository.atualizar_item(item)


def _item_from_payload(payload, item_id=None, criado_em=None):
    return Item(
        nome=_string(payload, "nome"),
        categoria=TipoItem(_string(payload, "tipo")),
        descricao=_string(payload, "descricao"),
        estado_conservacao=EstadoConservacao(
            _string(payload, "estado_conservacao")
        ),
        id_ponto_coleta=_positive_int(
            payload["id_ponto_coleta"], "id_ponto_coleta"
        ),
        id_doador=_string(payload, "id_doador"),
        disponibilidade=Disponibilidade(
            payload.get("disponibilidade", Disponibilidade.DISPONIVEL.value)
        ),
        id=item_id,
        criado_em=_parse_datetime(criado_em),
        quantidade_total=payload.get("quantidade_total", 1),
        quantidade_disponivel=payload.get("quantidade_disponivel"),
        limite_por_beneficiario=payload.get("limite_por_beneficiario", 1),
    )


def _validate_item_references(item):
    if not item_repository.doador_existe(item.id_doador):
        raise ValueError("Doador não encontrado ou não habilitado.")
    if not item_repository.ponto_de_coleta_existe(item.id_ponto_coleta):
        raise ValueError("Ponto de coleta não encontrado ou inativo.")


def _parse_datetime(value):
    if value is None:
        return None
    return datetime.fromisoformat(value)


def _require_fields(payload, fields):
    if not isinstance(payload, dict):
        raise ValueError("Envie um objeto JSON.")
    for field in fields:
        if field not in payload:
            raise ValueError(f"Campo obrigatório: {field}")


def _string(payload, field):
    value = payload[field]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Campo '{field}' deve ser um texto não vazio.")
    return value.strip()


def _number(payload, field):
    value = payload[field]
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"Campo '{field}' deve ser numérico.")
    return float(value)


def _positive_int(value, field):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"Campo '{field}' deve ser um inteiro positivo.")
    return value


