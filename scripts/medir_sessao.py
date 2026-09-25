"""Mede uma sessão de trabalho (tokens, maior contexto, compactações) e a carga fixa de arranque; registra no cofre.

Serve para comparar antes e depois das medidas do plano "Cofre como memória do projeto": sem promessa de economia, só medição.
Lê SOMENTE o registro da sessão cujo id você informar (nunca varre outras conversas) e só números, nunca o conteúdo das mensagens.

Uso:
    python scripts/medir_sessao.py --sessao ID [--registrar] [--observacao "texto"]
Códigos de saída: 0 ok; 2 uso inválido. Só biblioteca padrão.
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
COFRE_PADRAO = Path(r"C:\Users\marce\Cerebro Pessoal\Impressão 3D")
PASTA_REGISTROS_PADRAO = Path.home() / ".claude" / "projects" / "C--Users-marce-OneDrive-Documentos-PROJETOS-CLAUDE-PRODU--O"
NOME_NOTA = "Métricas de sessão.md"
CAMPOS_USO = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")


class ErroMedicao(ValueError):
    """Sessão ou argumento inválido."""


def caminho_da_sessao(id_sessao, pasta=PASTA_REGISTROS_PADRAO):
    if not re.fullmatch(r"[0-9a-fA-F-]{8,64}", id_sessao or ""):
        raise ErroMedicao("id de sessão inválido")
    caminho = Path(pasta) / f"{id_sessao}.jsonl"
    if not caminho.is_file():
        raise ErroMedicao(f"registro da sessão não encontrado: {caminho.name}")
    return caminho


def medir(caminho, id_sessao):
    """Números da sessão. Não guarda nem devolve texto de mensagem."""
    totais = {c: 0 for c in CAMPOS_USO}
    respostas = compactacoes = maior_contexto = 0
    carimbos, confirmou = [], False
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            try:
                d = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if not confirmou and d.get("sessionId"):
                if d["sessionId"] != id_sessao:
                    raise ErroMedicao("o registro não pertence à sessão informada; nada foi medido")
                confirmou = True
            if d.get("timestamp"):
                carimbos.append(d["timestamp"])
            if d.get("isCompactSummary") or (d.get("type") == "system" and "compact" in str(d.get("subtype", "")).lower()):
                compactacoes += 1
            mensagem = d.get("message") or {}
            uso = mensagem.get("usage")
            if mensagem.get("role") == "assistant" and isinstance(uso, dict):
                respostas += 1
                for c in CAMPOS_USO:
                    totais[c] += uso.get(c, 0) or 0
                contexto = sum(uso.get(c, 0) or 0 for c in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
                maior_contexto = max(maior_contexto, contexto)
    if not confirmou:
        raise ErroMedicao("o registro não traz o id da sessão; nada foi medido")
    duracao_h = None
    if len(carimbos) >= 2:
        f = lambda t: datetime.fromisoformat(t.replace("Z", "+00:00"))  # noqa: E731
        duracao_h = round((f(max(carimbos)) - f(min(carimbos))).total_seconds() / 3600, 1)
    return {"respostas": respostas, "tokens_gerados": totais["output_tokens"], "cache_lido": totais["cache_read_input_tokens"],
            "cache_criado": totais["cache_creation_input_tokens"], "entrada_direta": totais["input_tokens"],
            "maior_contexto": maior_contexto, "compactacoes": compactacoes, "duracao_h": duracao_h,
            "tamanho_mb": round(Path(caminho).stat().st_size / 1e6, 1)}


def carga_fixa(arquivos):
    """Bytes lidos a cada início de conversa. Só arquivos que existem entram; devolve (total, {nome: bytes})."""
    por_arquivo = {Path(a).name if Path(a).name != "CLAUDE.md" else str(Path(a).parent.name) + "/CLAUDE.md": Path(a).stat().st_size
                   for a in arquivos if Path(a).is_file()}
    return sum(por_arquivo.values()), por_arquivo


def arquivos_de_carga_fixa(raiz_repo=RAIZ, pasta_registros=PASTA_REGISTROS_PADRAO):
    return [Path.home() / ".claude" / "CLAUDE.md", Path(raiz_repo) / "CLAUDE.md", Path(pasta_registros) / "memory" / "MEMORY.md"]


def registrar_medicao(cofre, medicao, carga_bytes, sessao, observacao="", agora=None):
    cofre = Path(cofre)
    if not cofre.is_dir():
        raise ErroMedicao(f"cofre não encontrado: {cofre}")
    agora = agora or datetime.now()
    nota = cofre / NOME_NOTA
    if not nota.exists():
        nota.write_text(
            "---\ntipo: registro\nstatus: ativo\ndata: " + agora.strftime("%Y-%m-%d") +
            "\nresumo: Medições de sessão do projeto 3D (tokens, maior contexto, compactações, carga fixa de arranque) para comparar antes e "
            "depois do plano do cofre; sem promessa de economia.\nfonte: scripts/medir_sessao.py, lendo só o registro da sessão informada\n---\n"
            "# Métricas de sessão\n\nUma linha por medição. Compare com a linha de base marcada. Números do registro local da sessão; a "
            "carga fixa é o tamanho dos arquivos lidos a cada início (CLAUDE.md do usuário, CLAUDE.md do projeto e índice da memória).\n\n"
            "| Data | Sessão | Respostas | Tokens gerados | Cache lido | Maior contexto | Compactações | Duração (h) | Registro (MB) | Carga fixa (B) | Observação |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|\n", encoding="utf-8", newline="\n")
    f = lambda n: f"{n:,}".replace(",", ".") if isinstance(n, int) else str(n)  # noqa: E731
    linha = (f"| {agora.strftime('%Y-%m-%d %H:%M')} | {sessao[:8]} | {f(medicao['respostas'])} | {f(medicao['tokens_gerados'])} | "
             f"{f(medicao['cache_lido'])} | {f(medicao['maior_contexto'])} | {medicao['compactacoes']} | "
             f"{medicao['duracao_h'] if medicao['duracao_h'] is not None else '-'} | {medicao['tamanho_mb']} | {f(carga_bytes)} | "
             f"{observacao.replace('|', '/').strip() or '-'} |")
    texto = nota.read_text(encoding="utf-8").rstrip("\n")
    nota.write_text(texto + "\n" + linha + "\n", encoding="utf-8", newline="\n")
    return linha


def principal(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--sessao", required=True)
    p.add_argument("--registros", default=str(PASTA_REGISTROS_PADRAO))
    p.add_argument("--cofre", default=str(COFRE_PADRAO))
    p.add_argument("--registrar", action="store_true")
    p.add_argument("--observacao", default="")
    args = p.parse_args(argv)
    try:
        caminho = caminho_da_sessao(args.sessao, args.registros)
        m = medir(caminho, args.sessao)
        total, detalhe = carga_fixa(arquivos_de_carga_fixa(RAIZ, args.registros))
        for k, v in m.items():
            print(f"{k}: {v}")
        print(f"carga fixa de arranque: {total} B ({', '.join(f'{n}={b}' for n, b in detalhe.items())})")
        if args.registrar:
            print(registrar_medicao(args.cofre, m, total, args.sessao, args.observacao))
    except ErroMedicao as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(principal())
