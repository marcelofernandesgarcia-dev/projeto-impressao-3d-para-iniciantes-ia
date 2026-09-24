"""Exporta o banco do ebook para Markdown por capítulo, CSV, JSON e um relatório do que falta.

Uso: python ebook/exportar.py [--banco ARQUIVO] [--saida PASTA] [--situacao]
  --situacao: só imprime o que ainda não está verificado ou revisado, sem escrever arquivos.
Códigos de saída: 0 ok, 2 uso inválido, 3 falha de banco.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import banco  # noqa: E402
from banco import log  # noqa: E402

OK, ERRO_USO, ERRO_BANCO = 0, 2, 3

AVISO_IA = "> Conteúdo produzido com apoio de inteligência artificial."
AVISO_SEM_REVISAO = "> Aguardando revisão humana antes de publicar."


def marca_da_licao(licao):
    """Linhas de aviso de uma lição: apoio de IA (sempre visível) e revisão humana pendente."""
    linhas = []
    if licao["assistido_por_ia"]:
        linhas.append(AVISO_IA)
    if not licao["revisado_por_humano"]:
        linhas.append(AVISO_SEM_REVISAO)
    return linhas


def montar_capitulo(capitulo, licoes):
    """Markdown de um capítulo. Função pura: recebe dicionários, devolve texto."""
    partes = [f"# {capitulo['ordem']}. {capitulo['titulo']}", "",
              f"Público: {capitulo['publico']}. Status: {capitulo['status']}.", ""]
    if not licoes:
        partes += ["_Este capítulo ainda não tem conteúdo._", ""]
    for licao in licoes:
        partes += [f"## {licao['titulo']}", ""]
        origem = f"Fonte: `{licao['fonte_arquivo']}`" + (f" (fase {licao['fase']})" if licao["fase"] else "")
        partes += [origem, "", *marca_da_licao(licao), "", licao["texto"].strip(), ""]
    return "\n".join(partes).rstrip() + "\n"


def montar_medicoes(medicoes):
    """Tabela de medições com a natureza e o estado de verificação bem visíveis."""
    linhas = ["# Medições", "",
              "Valores marcados como não verificados ou provisórios não são resultado de teste real.", "",
              "| Descrição | Valor | Natureza | Método | Data | Verificado |", "|---|---|---|---|---|---|"]
    for m in medicoes:
        valor = f"{m['valor']:g} {m['unidade']}"
        linhas.append(f"| {m['descricao']} | {valor} | {m['natureza']} | {m['metodo']} | {m['data']} | {'sim' if m['verificado'] else 'NÃO'} |")
    return "\n".join(linhas) + "\n"


def montar_erros(erros):
    linhas = ["# Erros e correções", ""]
    for e in erros:
        linhas += [f"## {e['titulo']}", "", f"**O que deu errado:** {e['o_que_deu_errado']}", "",
                   f"**Causa:** {e['causa']}", "", f"**Correção:** {e['correcao']}", "", f"Fonte: `{e['fonte_arquivo']}`", ""]
    return "\n".join(linhas).rstrip() + "\n"


def situacao(licoes, medicoes, pendencias, capitulos):
    """O que falta para o ebook ficar publicável. Função pura sobre listas de dicionários."""
    return {
        "licoes_sem_capitulo": [f"{l['fonte_arquivo']} :: {l['titulo']}" for l in licoes if l["capitulo_id"] is None],
        "capitulos_vazios": [c["titulo"] for c in capitulos if not any(l["capitulo_id"] == c["id"] for l in licoes)],
        "medicoes_nao_verificadas": [m["descricao"] for m in medicoes if not m["verificado"]],
        "pendencias_abertas": [f"{p['descricao']} ({p['origem']})" for p in pendencias if p["status"] == "aberta"],
        "licoes_sem_revisao_humana": sum(1 for l in licoes if not l["revisado_por_humano"]),
        "total_licoes": len(licoes),
    }


def linhas_de(conexao, consulta):
    return [dict(linha) for linha in conexao.execute(consulta)]


def escrever(caminho, texto):
    caminho.write_text(texto, encoding="utf-8", newline="\n")


def exportar(conexao, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    capitulos = linhas_de(conexao, "SELECT * FROM capitulo ORDER BY ordem")
    licoes = linhas_de(conexao, "SELECT * FROM licao ORDER BY capitulo_id, fase, id")
    medicoes = linhas_de(conexao, "SELECT * FROM medicao ORDER BY id")
    erros = linhas_de(conexao, "SELECT * FROM erro_e_correcao ORDER BY id")
    pendencias = linhas_de(conexao, "SELECT * FROM pendencia ORDER BY id")
    fontes = linhas_de(conexao, "SELECT * FROM fonte ORDER BY id")
    for c in capitulos:
        doc = [l for l in licoes if l["capitulo_id"] == c["id"]]
        escrever(pasta / f"capitulo-{c['ordem']:02d}-{c['slug']}.md", montar_capitulo(c, doc))
    escrever(pasta / "medicoes.md", montar_medicoes(medicoes))
    escrever(pasta / "erros-e-correcoes.md", montar_erros(erros))
    escrever(pasta / "dados.json", json.dumps({"capitulos": capitulos, "licoes": licoes, "medicoes": medicoes, "erros": erros,
                                              "pendencias": pendencias, "fontes": fontes}, ensure_ascii=False, indent=2))
    with open(pasta / "medicoes.csv", "w", encoding="utf-8", newline="") as arquivo:
        colunas = ["descricao", "valor", "unidade", "natureza", "metodo", "data", "verificado", "fonte_arquivo"]
        escritor = csv.DictWriter(arquivo, fieldnames=colunas, extrasaction="ignore")
        escritor.writeheader()
        escritor.writerows(medicoes)
    return situacao(licoes, medicoes, pendencias, capitulos)


def imprimir_situacao(s):
    print(f"Lições: {s['total_licoes']} ({s['licoes_sem_revisao_humana']} sem revisão humana)")
    for titulo, chave in (("Sem capítulo", "licoes_sem_capitulo"), ("Capítulos vazios", "capitulos_vazios"),
                          ("Medições não verificadas", "medicoes_nao_verificadas"), ("Pendências abertas", "pendencias_abertas")):
        print(f"{titulo}: {len(s[chave])}")
        for item in s[chave][:10]:
            print(f"  - {item}")
        if len(s[chave]) > 10:
            print(f"  ... e mais {len(s[chave]) - 10}")


def principal(argv=None):
    analisador = argparse.ArgumentParser(description="Exporta o banco do ebook")
    analisador.add_argument("--banco", help="arquivo SQLite (padrão: ebook/ebook.sqlite)")
    analisador.add_argument("--saida", default=str(banco.PASTA / "saida"))
    analisador.add_argument("--situacao", action="store_true", help="só mostra o que falta, sem escrever arquivos")
    args = analisador.parse_args(argv)
    banco.configurar_log()
    caminho = Path(args.banco) if args.banco else banco.BANCO_PADRAO
    if not caminho.exists():
        print(f"ERRO: banco '{caminho.name}' não existe; rode `python ebook/importar.py` antes.", file=sys.stderr)
        return ERRO_USO
    try:
        conexao = banco.abrir(caminho)
        try:
            if args.situacao:
                imprimir_situacao(situacao(linhas_de(conexao, "SELECT * FROM licao"), linhas_de(conexao, "SELECT * FROM medicao"),
                                           linhas_de(conexao, "SELECT * FROM pendencia"), linhas_de(conexao, "SELECT * FROM capitulo")))
                return OK
            resumo = exportar(conexao, Path(args.saida))
        finally:
            conexao.close()
    except banco.ErroBanco as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return ERRO_BANCO
    except OSError as erro:
        log.error("falha ao escrever a saída", extra={"contexto": {"erro": type(erro).__name__}})
        print(f"ERRO: não foi possível escrever em '{args.saida}': {erro}", file=sys.stderr)
        return ERRO_USO
    imprimir_situacao(resumo)
    print(f"Exportado em {args.saida}")
    return OK


if __name__ == "__main__":
    sys.exit(principal())
