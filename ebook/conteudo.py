"""Funções puras do ebook: leitura de Markdown, classificação em capítulos e proteção de dados pessoais.

Não dependem de banco, disco nem rede; todos os limites e padrões chegam por parâmetro.
"""

import re


class ErroConteudo(ValueError):
    """Conteúdo ou configuração inválidos."""


_FRONTMATTER = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.DOTALL)
_CPF = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")
_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
_URL = re.compile(r"https?://[^\s)>\]]+")
_TITULO_MD = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
_FASE = re.compile(r"Fases?\s+([0-9]+[a-z]?(?:\s+e\s+[0-9]+[a-z]?)?)", re.IGNORECASE)


def remover_frontmatter(texto):
    return _FRONTMATTER.sub("", texto, count=1)


def dividir_em_secoes(markdown, minimo_caracteres=20):
    """Divide o Markdown em [(titulo, texto)]: o miolo sob o H1 vira a introdução; cada H2 vira uma seção.

    Seções com menos de `minimo_caracteres` de texto útil são descartadas.
    Cabeçalhos dentro de blocos de código (```) não contam.
    """
    if minimo_caracteres < 0:
        raise ErroConteudo("minimo_caracteres não pode ser negativo")
    corpo = remover_frontmatter(markdown)
    titulo_h1, atual, blocos, em_codigo = None, ("Introdução", []), [], False
    for linha in corpo.splitlines():
        if linha.lstrip().startswith("```"):
            em_codigo = not em_codigo
        casa = None if em_codigo else _TITULO_MD.match(linha)
        if casa and len(casa.group(1)) == 1 and titulo_h1 is None:
            titulo_h1 = casa.group(2)
            continue
        if casa and len(casa.group(1)) == 2:
            blocos.append(atual)
            atual = (casa.group(2), [])
            continue
        atual[1].append(linha)
    blocos.append(atual)
    secoes = []
    for titulo, linhas in blocos:
        texto = "\n".join(linhas).strip()
        if len(texto) >= minimo_caracteres:
            secoes.append((titulo if titulo != "Introdução" or not titulo_h1 else titulo_h1, texto))
    return secoes


def fase_do_nome(nome_arquivo):
    """'Registro - Fase 4b - Calibração...' -> '4b'; sem fase no nome devolve None."""
    casa = _FASE.search(nome_arquivo)
    return casa.group(1).lower().replace(" ", "") if casa else None


def capitulo_para(caminho_relativo, capitulos):
    """Slug do primeiro capítulo cujo padrão aparece no caminho; None se nenhum casar. O primeiro da lista vence."""
    caminho = caminho_relativo.replace("\\", "/")
    for capitulo in capitulos:
        if any(padrao in caminho for padrao in capitulo["padroes"]):
            return capitulo["slug"]
    return None


def validar_capitulos(capitulos):
    """Ordens e slugs únicos, títulos e padrões preenchidos."""
    if not capitulos:
        raise ErroConteudo("nenhum capítulo definido")
    ordens, slugs = set(), set()
    for c in capitulos:
        for campo in ("ordem", "slug", "titulo", "padroes"):
            if campo not in c:
                raise ErroConteudo(f"capítulo sem o campo '{campo}': {c}")
        if not c["padroes"] or not all(isinstance(p, str) and p for p in c["padroes"]):
            raise ErroConteudo(f"capítulo '{c['slug']}' precisa de ao menos um padrão de texto")
        if c["ordem"] in ordens or c["slug"] in slugs:
            raise ErroConteudo(f"ordem ou slug repetido: {c['ordem']} / {c['slug']}")
        ordens.add(c["ordem"])
        slugs.add(c["slug"])
    return capitulos


def contem_dado_sensivel(texto):
    """Devolve a lista de tipos de dado pessoal achados no texto (CPF e e-mail); vazia se nada."""
    achados = []
    if _CPF.search(texto):
        achados.append("cpf")
    if _EMAIL.search(texto):
        achados.append("email")
    return achados


_CAMINHO_PESSOAL = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s`'\"|)]+", re.IGNORECASE)


def mascarar_caminhos(texto):
    r"""Troca o início de caminhos de pasta de usuário do Windows (C:\Users\nome) por <pasta do usuário>; o resto do caminho fica."""
    return _CAMINHO_PESSOAL.sub("<pasta do usuário>", texto)


def extrair_pendencias(secoes, titulos=("pendências", "pendencias", "lacunas", "limites", "riscos")):
    """Itens de lista sob seções cujo título começa com um dos `titulos` (sem diferenciar maiúsculas)."""
    itens = []
    for titulo, texto in secoes:
        if not titulo.lower().startswith(tuple(titulos)):
            continue
        for linha in texto.splitlines():
            casa = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*\S)\s*$", linha)
            if casa:
                itens.append(casa.group(1))
    return itens


def extrair_links(texto):
    """URLs http(s) do texto, sem repetição e na ordem de aparição, sem pontuação final."""
    vistos, saida = set(), []
    for url in _URL.findall(texto):
        url = url.rstrip(".,;:")
        if url not in vistos:
            vistos.add(url)
            saida.append(url)
    return saida


def tipo_da_fonte(url):
    if re.search(r"youtube\.com|youtu\.be", url):
        return "video"
    if re.search(r"docs?\.|documentation|/docs?/|wiki\.", url):
        return "documentacao"
    return "link"
