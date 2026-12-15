PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS usuario (
    usuario_id TEXT PRIMARY KEY,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    senha_hash TEXT NOT NULL,
    criado_em TEXT NOT NULL,
    ativo INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0, 1))
);

CREATE TABLE IF NOT EXISTS doador (
    usuario_id TEXT PRIMARY KEY,
    habilitado_em TEXT NOT NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuario(usuario_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS beneficiario (
    usuario_id TEXT PRIMARY KEY,
    habilitado_em TEXT NOT NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuario(usuario_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS ponto_de_coleta (
    endereco_id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_do_local TEXT NOT NULL,
    endereco TEXT NOT NULL,
    cidade TEXT NOT NULL,
    estado TEXT NOT NULL CHECK (length(estado) = 2),
    cep TEXT NOT NULL CHECK (length(cep) = 9),
    latitude REAL NOT NULL CHECK (latitude BETWEEN -90 AND 90),
    longitude REAL NOT NULL CHECK (longitude BETWEEN -180 AND 180),
    ativo INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0, 1))
);

CREATE INDEX IF NOT EXISTS idx_ponto_localizacao
    ON ponto_de_coleta(cidade, estado);

CREATE TABLE IF NOT EXISTS item (
    item_id TEXT PRIMARY KEY,
    nome TEXT NOT NULL,
    tipo TEXT NOT NULL,
    descricao TEXT NOT NULL,
    estado_conservacao TEXT NOT NULL,
    quantidade_total INTEGER NOT NULL CHECK (quantidade_total > 0),
    quantidade_disponivel INTEGER NOT NULL
        CHECK (quantidade_disponivel >= 0 AND quantidade_disponivel <= quantidade_total),
    limite_por_beneficiario INTEGER NOT NULL CHECK (limite_por_beneficiario > 0),
    status TEXT NOT NULL CHECK (status IN ('disponivel', 'indisponivel')),
    criado_em TEXT NOT NULL,
    endereco_id INTEGER NOT NULL,
    doador_id TEXT NOT NULL,
    FOREIGN KEY (endereco_id) REFERENCES ponto_de_coleta(endereco_id),
    FOREIGN KEY (doador_id) REFERENCES doador(usuario_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_item_tipo_status ON item(tipo, status);

CREATE TABLE IF NOT EXISTS imagem (
    imagem_id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_id TEXT NOT NULL,
    imagem BLOB NOT NULL,
    texto_alternativo TEXT,
    criada_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (item_id) REFERENCES item(item_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS reserva (
    reserva_id TEXT PRIMARY KEY,
    beneficiario_id TEXT NOT NULL,
    item_id TEXT NOT NULL,
    quantidade_solicitada INTEGER NOT NULL CHECK (quantidade_solicitada > 0),
    status_da_reserva TEXT NOT NULL DEFAULT 'pendente'
        CHECK (status_da_reserva IN ('pendente', 'confirmada', 'cancelada', 'concluida')),
    solicitada_em TEXT NOT NULL,
    atualizada_em TEXT NOT NULL,
    concluida_em TEXT,
    FOREIGN KEY (beneficiario_id) REFERENCES beneficiario(usuario_id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES item(item_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_reserva_status ON reserva(status_da_reserva);

CREATE TABLE IF NOT EXISTS entrega (
    entrega_id INTEGER PRIMARY KEY AUTOINCREMENT,
    reserva_id TEXT NOT NULL UNIQUE,
    endereco_id INTEGER NOT NULL,
    quantidade_entregue INTEGER NOT NULL CHECK (quantidade_entregue > 0),
    entregue_em TEXT NOT NULL,
    status_da_entrega TEXT NOT NULL,
    FOREIGN KEY (reserva_id) REFERENCES reserva(reserva_id) ON DELETE CASCADE,
    FOREIGN KEY (endereco_id) REFERENCES ponto_de_coleta(endereco_id)
);

CREATE TABLE IF NOT EXISTS retirada (
    retirada_id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo_retirada TEXT NOT NULL UNIQUE,
    codigo_expira_em TEXT NOT NULL,
    reserva_id TEXT NOT NULL UNIQUE,
    endereco_id INTEGER NOT NULL,
    retirada_em TEXT,
    status_da_retirada TEXT NOT NULL,
    FOREIGN KEY (reserva_id) REFERENCES reserva(reserva_id) ON DELETE CASCADE,
    FOREIGN KEY (endereco_id) REFERENCES ponto_de_coleta(endereco_id)
);

CREATE TABLE IF NOT EXISTS avaliacao (
    avaliacao_id INTEGER PRIMARY KEY AUTOINCREMENT,
    nota INTEGER NOT NULL CHECK (nota BETWEEN 1 AND 5),
    comentario TEXT,
    retirada_id INTEGER NOT NULL UNIQUE,
    criada_em TEXT NOT NULL,
    FOREIGN KEY (retirada_id) REFERENCES retirada(retirada_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_avaliacao_nota ON avaliacao(nota);

CREATE TABLE IF NOT EXISTS impacto (
    impacto_id INTEGER PRIMARY KEY AUTOINCREMENT,
    economia_estimada REAL NOT NULL DEFAULT 0 CHECK (economia_estimada >= 0),
    residuos_evitados REAL NOT NULL DEFAULT 0 CHECK (residuos_evitados >= 0),
    retirada_id INTEGER NOT NULL UNIQUE,
    registrado_em TEXT NOT NULL,
    FOREIGN KEY (retirada_id) REFERENCES retirada(retirada_id) ON DELETE CASCADE
);
