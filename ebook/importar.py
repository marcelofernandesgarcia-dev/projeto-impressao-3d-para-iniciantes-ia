"""Importa as notas do projeto e os dados curados para o banco SQLite do ebook.

Uso: python ebook/importar.py [--cofre PASTA] [--banco ARQUIVO]
Padrão: lê `cofre-obsidian/` e `docs/` do repositório. Rodar de novo atualiza sem duplicar.
Códigos de saída: 0 ok, 2 uso ou configuração inválida, 3 falha de banco.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import banco  # noqa: E402
import conteudo  # noqa: E402
import curadoria  # noqa: E402
from banco import log  # noqa: E402

OK, ERRO_USO, ERRO_BANCO = 0, 2, 3


def carregar_json(caminho):
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as erro:
        raise conteudo.ErroConteudo(f"não foi possível ler '{Path(caminho).name}': {erro}") from erro


def gravar_capitulos(conexao, capitulos, publico):
    for c in capitulos:
        conexao.execute(
            "INSERT INTO capitulo (ordem, slug, titulo, publico) VALUES (?, ?, ?, ?) "
            "ON CONFLICT(slug) DO UPDATE SET ordem = excluded.ordem, titulo = excluded.titulo, publico = excluded.publico",
            (c["ordem"], c["slug"], c["titulo"], publico))


def arquivos_de_texto(pastas, excluir):
    """(caminho, nome relativo à raiz do repositório) dos .md das pastas, sem os excluídos."""
    achados = []
    for pasta in pastas:
        pasta = Path(pasta)
        if not pasta.exists():
            continue
        for arquivo in sorted(pasta.rglob("*.md")):
            relativo = arquivo.relative_to(pasta.parent).as_posix()
            if any(padrao in relativo for padrao in excluir):
                continue
            achados.append((arquivo, relativo))
    return achados


def importar_notas(conexao, arquivos, capitulos, resumo):
    ids = {linha["slug"]: linha["id"] for linha in conexao.execute("SELECT id, slug FROM capitulo")}
    for arquivo, relativo in arquivos:
        try:
            texto = arquivo.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as erro:
            log.error("arquivo ilegível; ignorado", extra={"contexto": {"arquivo": relativo, "erro": type(erro).__name__}})
            resumo["arquivos_ilegiveis"] += 1
            continue
        secoes = conteudo.dividir_em_secoes(texto)
        slug = conteudo.capitulo_para(relativo, capitulos)
        fase = conteudo.fase_do_nome(arquivo.name)
        for titulo, corpo in secoes:
            achados = conteudo.contem_dado_sensivel(titulo + "\n" + corpo)
            if achados:
                log.warning("seção com dado pessoal; não importada", extra={"contexto": {"arquivo": relativo, "secao": titulo, "tipos": achados}})
                resumo["secoes_barradas"] += 1
                continue
            conexao.execute(
                "INSERT INTO licao (capitulo_id, fase, titulo, texto, fonte_arquivo, atualizado_em) VALUES (?, ?, ?, ?, ?, ?) "
                "ON CONFLICT(fonte_arquivo, titulo) DO UPDATE SET texto = excluded.texto, fase = excluded.fase, "
                "capitulo_id = excluded.capitulo_id, atualizado_em = excluded.atualizado_em",
                (ids.get(slug), fase, conteudo.mascarar_caminhos(titulo), conteudo.mascarar_caminhos(corpo), relativo, banco.agora()))
            resumo["licoes"] += 1
        for descricao in conteudo.extrair_pendencias(secoes):
            if conteudo.contem_dado_sensivel(descricao):
                resumo["secoes_barradas"] += 1
                continue
            conexao.execute("INSERT OR IGNORE INTO pendencia (descricao, origem) VALUES (?, ?)", (descricao, relativo))
        for url in conteudo.extrair_links(texto):
            conexao.execute("INSERT OR IGNORE INTO fonte (titulo, url, tipo) VALUES (?, ?, ?)",
                            (arquivo.stem, url, conteudo.tipo_da_fonte(url)))


def importar_curados(conexao, pasta, resumo):
    for item in carregar_json(pasta / "medicoes.json"):
        m = curadoria.validar_medicao(item)
        conexao.execute(
            "INSERT INTO medicao (descricao, valor, unidade, natureza, metodo, data, verificado, fonte_arquivo) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?) ON CONFLICT(descricao, data) DO UPDATE SET valor = excluded.valor, "
            "unidade = excluded.unidade, natureza = excluded.natureza, metodo = excluded.metodo, verificado = excluded.verificado",
            (m["descricao"], m["valor"], m["unidade"], m["natureza"], m["metodo"], m["data"], int(m["verificado"]), m["fonte_arquivo"]))
        resumo["medicoes"] += 1
    for item in carregar_json(pasta / "erros.json"):
        e = curadoria.validar_erro(item)
        conexao.execute(
            "INSERT INTO erro_e_correcao (titulo, o_que_deu_errado, causa, correcao, fonte_arquivo) VALUES (?, ?, ?, ?, ?) "
            "ON CONFLICT(titulo) DO UPDATE SET o_que_deu_errado = excluded.o_que_deu_errado, causa = excluded.causa, "
            "correcao = excluded.correcao",
            (e["titulo"], e["o_que_deu_errado"], e["causa"], e["correcao"], e["fonte_arquivo"]))
        resumo["erros"] += 1


def importar_referencias(conexao, pasta_cofre, resumo):
    """Lê as notas de `Referências/` do cofre (só texto; imagens nunca entram no banco) e grava a tabela `referencia`."""
    pasta = Path(pasta_cofre) / "Referências"
    resumo.setdefault("referencias", 0)
    if not pasta.is_dir():
        return
    for arquivo in sorted(pasta.rglob("*.md")):
        try:
            texto = arquivo.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            resumo["arquivos_ilegiveis"] = resumo.get("arquivos_ilegiveis", 0) + 1
            continue
        ref = curadoria.ler_referencia(texto, arquivo.stem, arquivo.relative_to(pasta_cofre).as_posix())
        if ref is None:
            continue
        curadoria.validar_referencia(ref)
        conexao.execute(
            "INSERT INTO referencia (nota, titulo, origem, data, direitos, privacidade, fonte_arquivo) VALUES (?, ?, ?, ?, ?, ?, ?) "
            "ON CONFLICT(nota) DO UPDATE SET titulo = excluded.titulo, origem = excluded.origem, data = excluded.data, "
            "direitos = excluded.direitos, privacidade = excluded.privacidade, fonte_arquivo = excluded.fonte_arquivo",
            (ref["nota"], ref["titulo"], ref["origem"], ref["data"], ref["direitos"], ref["privacidade"], ref["fonte_arquivo"]))
        resumo["referencias"] += 1


def executar(args):
    config = carregar_json(banco.PASTA / "capitulos.json")
    capitulos = conteudo.validar_capitulos(config["capitulos"])
    pastas = [Path(args.cofre) if args.cofre else banco.RAIZ / "cofre-obsidian", banco.RAIZ / "docs"]
    if not any(Path(p).exists() for p in pastas):
        raise conteudo.ErroConteudo("nenhuma pasta de notas encontrada; use --cofre para indicar o cofre")
    resumo = {"licoes": 0, "medicoes": 0, "erros": 0, "secoes_barradas": 0, "arquivos_ilegiveis": 0}
    conexao = banco.abrir(args.banco)
    try:
        with conexao:  # uma transação: se algo falhar, nada fica pela metade
            gravar_capitulos(conexao, capitulos, config.get("publico", "iniciante"))
            importar_notas(conexao, arquivos_de_texto(pastas, config.get("excluir_arquivos", [])), capitulos, resumo)
            importar_curados(conexao, banco.PASTA, resumo)
            importar_referencias(conexao, pastas[0], resumo)
    finally:
        conexao.close()
    return resumo


def principal(argv=None):
    analisador = argparse.ArgumentParser(description="Importa as notas do projeto para o banco do ebook")
    analisador.add_argument("--cofre", help="pasta com as notas (padrão: cofre-obsidian/ do repositório)")
    analisador.add_argument("--banco", help="arquivo SQLite de saída (padrão: ebook/ebook.sqlite)")
    args = analisador.parse_args(argv)
    correlacao = banco.configurar_log()
    try:
        resumo = executar(args)
    except conteudo.ErroConteudo as erro:
        log.error("configuração ou uso inválido", extra={"contexto": {"detalhe": str(erro)}})
        print(f"ERRO: {erro}", file=sys.stderr)
        return ERRO_USO
    except banco.ErroBanco as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return ERRO_BANCO
    log.info("importação concluída", extra={"contexto": {**resumo, "correlacao_execucao": correlacao}})
    print("Importado: {licoes} seções, {medicoes} medições, {erros} erros e correções, {referencias} referências.".format(**resumo))
    if resumo["secoes_barradas"]:
        print(f"Atenção: {resumo['secoes_barradas']} trecho(s) com dado pessoal (CPF ou e-mail) não foram importados.", file=sys.stderr)
    return OK


if __name__ == "__main__":
    sys.exit(principal())
