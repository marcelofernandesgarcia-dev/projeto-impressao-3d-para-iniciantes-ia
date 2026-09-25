"""Validação das medições e dos erros curados à mão (medicoes.json, erros.json).

Funções puras. A regra central: nenhum valor entra no banco sem unidade, método, data, natureza e o campo `verificado`.
"""

import re

from conteudo import ErroConteudo

NATUREZAS = ("medido_no_modelo", "medido_no_gcode", "calculado", "estimado_pelo_fatiador", "valor_provisorio", "medido_na_peca_real")


def validar_medicao(m):
    """Confere uma medição curada. Devolve o próprio dicionário ou levanta ErroConteudo com o motivo."""
    for campo in ("descricao", "valor", "unidade", "natureza", "metodo", "data", "verificado", "fonte_arquivo"):
        if campo not in m:
            raise ErroConteudo(f"medição sem o campo '{campo}': {m.get('descricao', m)}")
    if isinstance(m["valor"], bool) or not isinstance(m["valor"], (int, float)):
        raise ErroConteudo(f"valor não numérico em '{m['descricao']}'")
    if not isinstance(m["verificado"], bool):
        raise ErroConteudo(f"'verificado' deve ser verdadeiro ou falso em '{m['descricao']}'")
    if not str(m["unidade"]).strip() or not str(m["metodo"]).strip():
        raise ErroConteudo(f"unidade e método são obrigatórios em '{m['descricao']}'")
    if m["natureza"] not in NATUREZAS:
        raise ErroConteudo(f"natureza inválida '{m['natureza']}' em '{m['descricao']}'")
    if m["natureza"] == "valor_provisorio" and m["verificado"]:
        raise ErroConteudo(f"valor provisório não pode ser marcado como verificado: '{m['descricao']}'")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(m["data"])):
        raise ErroConteudo(f"data deve ser AAAA-MM-DD em '{m['descricao']}'")
    return m


ORIGENS_DE_REFERENCIA = ("obra_do_autor", "imagem_de_ia", "terceiros")


def validar_referencia(r):
    """Uma referência arquivada precisa de nota, título, origem válida, data, direitos, privacidade e arquivo de origem."""
    for campo in ("nota", "titulo", "origem", "data", "direitos", "privacidade", "fonte_arquivo"):
        if not str(r.get(campo, "")).strip():
            raise ErroConteudo(f"referência sem o campo '{campo}': {r.get('nota', r)}")
    if r["origem"] not in ORIGENS_DE_REFERENCIA:
        raise ErroConteudo(f"origem de referência inválida '{r['origem']}' em '{r['nota']}'")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(r["data"])):
        raise ErroConteudo(f"data deve ser AAAA-MM-DD em '{r['nota']}'")
    return r


def ler_referencia(texto, nota, fonte_arquivo):
    """Extrai os metadados de uma nota de referência (frontmatter simples) e o título (primeiro '# ')."""
    quadro = texto.split("\n---")[0]
    if "tipo: referencia" not in quadro:
        return None
    campos = dict(re.findall(r"^([a-z_]+):\s*(.+)$", quadro, flags=re.MULTILINE))
    titulo = next((l[2:].strip() for l in texto.split("\n") if l.startswith("# ")), nota)
    return {"nota": nota, "titulo": titulo, "origem": campos.get("origem", ""), "data": campos.get("data", ""),
            "direitos": campos.get("direitos", ""), "privacidade": campos.get("privacidade", ""), "fonte_arquivo": fonte_arquivo}


def validar_erro(e):
    """Um erro curado precisa dizer o que deu errado, a causa e a correção."""
    for campo in ("titulo", "o_que_deu_errado", "causa", "correcao", "fonte_arquivo"):
        if not str(e.get(campo, "")).strip():
            raise ErroConteudo(f"erro curado sem o campo '{campo}': {e.get('titulo', e)}")
    return e
