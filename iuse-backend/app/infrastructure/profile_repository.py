from app.infrastructure.database import get_db


def criar_perfil(usuario, tipo):
    database = get_db()
    database.execute(
        """
        INSERT INTO usuario (usuario_id, nome, email, senha_hash, criado_em)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            usuario.id,
            usuario.nome,
            usuario.email,
            usuario.senha_hash,
            usuario.criado_em.isoformat(),
        ),
    )
    database.execute(
        f"INSERT INTO {tipo} (usuario_id, habilitado_em) VALUES (?, ?)",
        (usuario.id, usuario.criado_em.isoformat()),
    )
    database.commit()
    return {
        "id": usuario.id,
        "nome": usuario.nome,
        "email": usuario.email,
        "tipo": tipo,
        "criado_em": usuario.criado_em.isoformat(),
    }


def criar_ponto_de_coleta(ponto):
    database = get_db()
    cursor = database.execute(
        """
        INSERT INTO ponto_de_coleta (
            nome_do_local, endereco, cidade, estado, cep, latitude, longitude
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            ponto.nome_do_local,
            ponto.endereco,
            ponto.cidade,
            ponto.estado,
            ponto.cep,
            ponto.latitude,
            ponto.longitude,
        ),
    )
    database.commit()
    return obter_ponto_de_coleta(cursor.lastrowid)


def listar_pontos_de_coleta():
    rows = get_db().execute(
        "SELECT * FROM ponto_de_coleta WHERE ativo = 1 ORDER BY endereco_id"
    ).fetchall()
    return [_ponto_para_dict(row) for row in rows]


def obter_ponto_de_coleta(endereco_id):
    row = get_db().execute(
        "SELECT * FROM ponto_de_coleta WHERE endereco_id = ?", (endereco_id,)
    ).fetchone()
    return _ponto_para_dict(row) if row is not None else None


def _ponto_para_dict(row):
    return {
        "endereco_id": row["endereco_id"],
        "nome_do_local": row["nome_do_local"],
        "endereco": row["endereco"],
        "cidade": row["cidade"],
        "estado": row["estado"],
        "cep": row["cep"],
        "latitude": row["latitude"],
        "longitude": row["longitude"],
        "ativo": bool(row["ativo"]),
    }
