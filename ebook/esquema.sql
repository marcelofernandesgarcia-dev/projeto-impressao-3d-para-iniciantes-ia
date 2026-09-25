-- Banco de dados do ebook (SQLite). Regenerável a partir de `importar.py` e dos JSON curados; não é versionado.
-- Regras: nenhum dado pessoal; nenhum valor sem o campo `verificado`; todo conteúdo marca se teve apoio de IA e se já foi revisado por humano.
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS capitulo (
    id      INTEGER PRIMARY KEY,
    ordem   INTEGER NOT NULL UNIQUE,
    slug    TEXT    NOT NULL UNIQUE,
    titulo  TEXT    NOT NULL,
    publico TEXT    NOT NULL DEFAULT 'iniciante',
    status  TEXT    NOT NULL DEFAULT 'rascunho' CHECK (status IN ('rascunho', 'revisao', 'pronto'))
);

CREATE TABLE IF NOT EXISTS licao (
    id                  INTEGER PRIMARY KEY,
    capitulo_id         INTEGER REFERENCES capitulo(id) ON DELETE SET NULL,
    fase                TEXT,
    titulo              TEXT    NOT NULL,
    texto               TEXT    NOT NULL,
    nivel               INTEGER NOT NULL DEFAULT 1 CHECK (nivel BETWEEN 1 AND 3),
    fonte_arquivo       TEXT    NOT NULL,
    assistido_por_ia    INTEGER NOT NULL DEFAULT 1 CHECK (assistido_por_ia IN (0, 1)),
    revisado_por_humano INTEGER NOT NULL DEFAULT 0 CHECK (revisado_por_humano IN (0, 1)),
    atualizado_em       TEXT    NOT NULL,
    UNIQUE (fonte_arquivo, titulo)
);

CREATE TABLE IF NOT EXISTS medicao (
    id            INTEGER PRIMARY KEY,
    licao_id      INTEGER REFERENCES licao(id) ON DELETE SET NULL,
    descricao     TEXT    NOT NULL,
    valor         REAL    NOT NULL,
    unidade       TEXT    NOT NULL CHECK (length(unidade) > 0),
    natureza      TEXT    NOT NULL CHECK (natureza IN
                    ('medido_no_modelo', 'medido_no_gcode', 'calculado', 'estimado_pelo_fatiador', 'valor_provisorio', 'medido_na_peca_real')),
    metodo        TEXT    NOT NULL CHECK (length(metodo) > 0),
    data          TEXT    NOT NULL,
    verificado    INTEGER NOT NULL CHECK (verificado IN (0, 1)),
    fonte_arquivo TEXT    NOT NULL,
    UNIQUE (descricao, data)
);

CREATE TABLE IF NOT EXISTS erro_e_correcao (
    id                INTEGER PRIMARY KEY,
    licao_id          INTEGER REFERENCES licao(id) ON DELETE SET NULL,
    titulo            TEXT NOT NULL UNIQUE,
    o_que_deu_errado  TEXT NOT NULL,
    causa             TEXT NOT NULL,
    correcao          TEXT NOT NULL,
    fonte_arquivo     TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS trecho_de_codigo (
    id           INTEGER PRIMARY KEY,
    licao_id     INTEGER REFERENCES licao(id) ON DELETE SET NULL,
    arquivo      TEXT    NOT NULL,
    linha_inicio INTEGER NOT NULL CHECK (linha_inicio >= 1),
    linha_fim    INTEGER NOT NULL,
    explicacao   TEXT    NOT NULL,
    CHECK (linha_fim >= linha_inicio)
);

CREATE TABLE IF NOT EXISTS figura (
    id              INTEGER PRIMARY KEY,
    licao_id        INTEGER REFERENCES licao(id) ON DELETE SET NULL,
    arquivo         TEXT NOT NULL UNIQUE,
    legenda         TEXT NOT NULL,
    texto_alternativo TEXT NOT NULL CHECK (length(texto_alternativo) > 0)
);

CREATE TABLE IF NOT EXISTS fonte (
    id         INTEGER PRIMARY KEY,
    titulo     TEXT NOT NULL,
    url        TEXT NOT NULL UNIQUE,
    tipo       TEXT NOT NULL CHECK (tipo IN ('video', 'link', 'documentacao')),
    licenca    TEXT NOT NULL DEFAULT 'nao_avaliada',
    observacao TEXT
);

CREATE TABLE IF NOT EXISTS referencia (
    id            INTEGER PRIMARY KEY,
    nota          TEXT NOT NULL UNIQUE,
    titulo        TEXT NOT NULL,
    origem        TEXT NOT NULL CHECK (origem IN ('obra_do_autor', 'imagem_de_ia', 'terceiros')),
    data          TEXT NOT NULL CHECK (data GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
    direitos      TEXT NOT NULL,
    privacidade   TEXT NOT NULL,
    fonte_arquivo TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS pendencia (
    id         INTEGER PRIMARY KEY,
    descricao  TEXT NOT NULL,
    origem     TEXT NOT NULL,
    status     TEXT NOT NULL DEFAULT 'aberta' CHECK (status IN ('aberta', 'resolvida')),
    UNIQUE (descricao, origem)
);
