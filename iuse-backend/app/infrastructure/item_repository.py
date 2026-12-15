from app.infrastructure.database import get_db


def doador_existe(doador_id):
    row = get_db().execute(
        "SELECT 1 FROM doador WHERE usuario_id = ?", (doador_id,)
    ).fetchone()
    return row is not None


def ponto_de_coleta_existe(endereco_id):
    row = get_db().execute(
        "SELECT 1 FROM ponto_de_coleta WHERE endereco_id = ? AND ativo = 1",
        (endereco_id,),
    ).fetchone()
    return row is not None


def criar_item(item):
    database = get_db()
    database.execute(
        """
        INSERT INTO item (
            item_id, nome, tipo, descricao, estado_conservacao,
            quantidade_total, quantidade_disponivel, limite_por_beneficiario,
            status, criado_em, endereco_id, doador_id
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            item.id,
            item.nome,
            item.tipo.value,
            item.descricao,
            item.estado_conservacao.value,
            item.quantidade_total,
            item.quantidade_disponivel,
            item.limite_por_beneficiario,
            item.disponibilidade.value,
            item.criado_em.isoformat(),
            item.id_ponto_coleta,
            item.id_doador,
        ),
    )
    database.commit()
    return obter_item(item.id)


def listar_itens():
    rows = get_db().execute(
        "SELECT * FROM item ORDER BY criado_em, item_id"
    ).fetchall()
    return [_item_para_dict(row) for row in rows]


def obter_item(item_id):
    row = get_db().execute(
        "SELECT * FROM item WHERE item_id = ?", (item_id,)
    ).fetchone()
    return _item_para_dict(row) if row is not None else None


def atualizar_item(item):
    database = get_db()
    database.execute(
        """
        UPDATE item
        SET nome = ?, tipo = ?, descricao = ?, estado_conservacao = ?,
            quantidade_total = ?, quantidade_disponivel = ?,
            limite_por_beneficiario = ?, status = ?, endereco_id = ?
        WHERE item_id = ?
        """,
        (
            item.nome,
            item.tipo.value,
            item.descricao,
            item.estado_conservacao.value,
            item.quantidade_total,
            item.quantidade_disponivel,
            item.limite_por_beneficiario,
            item.disponibilidade.value,
            item.id_ponto_coleta,
            item.id,
        ),
    )
    database.commit()
    return obter_item(item.id)


def remover_item(item_id):
    database = get_db()
    cursor = database.execute("DELETE FROM item WHERE item_id = ?", (item_id,))
    database.commit()
    return cursor.rowcount > 0


def _item_para_dict(row):
    return {
        "id": row["item_id"],
        "nome": row["nome"],
        "tipo": row["tipo"],
        "descricao": row["descricao"],
        "estado_conservacao": row["estado_conservacao"],
        "disponibilidade": row["status"],
        "quantidade_total": row["quantidade_total"],
        "quantidade_disponivel": row["quantidade_disponivel"],
        "limite_por_beneficiario": row["limite_por_beneficiario"],
        "id_ponto_coleta": row["endereco_id"],
        "id_doador": row["doador_id"],
        "criado_em": row["criado_em"],
    }
