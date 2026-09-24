"""Acesso ao banco SQLite do ebook: criação do esquema e log estruturado."""

import json
import logging
import sqlite3
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

PASTA = Path(__file__).resolve().parent
RAIZ = PASTA.parent
ESQUEMA = PASTA / "esquema.sql"
BANCO_PADRAO = PASTA / "ebook.sqlite"

log = logging.getLogger("ebook")


class ErroBanco(RuntimeError):
    """Falha ao abrir ou criar o banco."""


def configurar_log(correlacao=None):
    """Log estruturado em JSON no stderr, com identificador de correlação (sem conteúdo dos textos)."""
    correlacao = correlacao or uuid.uuid4().hex[:8]

    class Formato(logging.Formatter):
        def format(self, registro):
            return json.dumps({"nivel": registro.levelname, "mensagem": registro.getMessage(), "correlacao": correlacao,
                               **getattr(registro, "contexto", {})}, ensure_ascii=False)

    log.handlers.clear()
    manipulador = logging.StreamHandler(sys.stderr)
    manipulador.setFormatter(Formato())
    log.addHandler(manipulador)
    log.setLevel(logging.INFO)
    return correlacao


def agora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def abrir(caminho=None):
    """Abre (e cria, se preciso) o banco e aplica o esquema. Chaves estrangeiras sempre ligadas."""
    caminho = Path(caminho or BANCO_PADRAO)
    conexao = None
    try:
        caminho.parent.mkdir(parents=True, exist_ok=True)
        conexao = sqlite3.connect(caminho)
        conexao.row_factory = sqlite3.Row
        conexao.execute("PRAGMA foreign_keys = ON")
        conexao.executescript(ESQUEMA.read_text(encoding="utf-8"))
    except (sqlite3.DatabaseError, OSError) as erro:
        if conexao is not None:
            conexao.close()          # não deixa o arquivo preso (no Windows impede apagar o banco ruim)
        log.error("falha ao abrir o banco", extra={"contexto": {"arquivo": caminho.name, "erro": type(erro).__name__}})
        raise ErroBanco(f"não foi possível abrir o banco '{caminho.name}': {erro}. "
                        "Se o arquivo estiver corrompido, apague-o e rode o importador de novo.") from erro
    return conexao
