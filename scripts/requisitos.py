"""Requisitos verificáveis de uma peça (params/<modelo>.requisitos.json).

Funções puras, só biblioteca padrão. Um requisito só vale se dá para prová-lo: tem texto com "deve", critério,
método de verificação e a origem do critério. Termos vagos ("fácil", "seguro") exigem critério numérico.
Formato do arquivo:
    {"modelo": "nome", "requisitos": [ {id, texto, tipo, metodo, criterio, natureza_criterio, fonte, verificacao?,
                                        estado_manual?, evidencia?} ]}
A execução das verificações automáticas fica em scripts/espacial.py (fase F3).
"""

import re

from regras import ErroConfiguracao

TIPOS = ("fabricacao", "espacial", "uso", "ambiente", "acesso")
METODOS = ("inspecao", "analise", "demonstracao", "teste")
NATUREZAS_CRITERIO = ("medido", "informado", "decisao_do_usuario", "hipotese", "norma")
ESTADOS_MANUAIS = ("pendente", "verificado", "reprovado")

# Tipos de verificação automática (método "analise") e os campos obrigatórios de cada um.
TIPOS_VERIFICACAO = {
    "retencao": ("peca", "componente", "limite_mm", "passo_mm", "modos_livres_permitidos"),
    "folga_minima": ("peca", "componente", "direcao", "minimo_mm"),
    "interferencia": ("a", "b", "maximo_mm3"),
    "zona_livre": ("peca", "referencia", "zonas"),
    "empilhamento": ("cadeia", "folga_minima_mm"),
}

# Termos que o INCOSE manda evitar por serem vagos; se aparecem no texto, o critério precisa de número.
TERMOS_VAGOS = ("adequad", "robust", "suficiente", "facil", "fácil", "rapid", "rápid", "segur", "confortavel",
                "confortável", "resistente", "bom ", "boa ", "estavel", "estável", "firme", "leve", "simples")

_ID = re.compile(r"^R\d{1,3}$")


def _texto_ok(valor):
    return isinstance(valor, str) and valor.strip() != ""


def validar_requisito(req):
    """Valida um requisito. Devolve o próprio dicionário; levanta ErroConfiguracao com a lista de problemas."""
    if not isinstance(req, dict):
        raise ErroConfiguracao(f"requisito inválido: {req!r}")
    rotulo = req.get("id", "?")
    problemas = []

    if not isinstance(req.get("id"), str) or not _ID.match(req["id"]):
        problemas.append("id deve ter a forma R1, R2, ...")
    if not _texto_ok(req.get("texto")):
        problemas.append("texto ausente")
    elif not re.search(r"\bdeve(m)?\b", req["texto"], re.IGNORECASE):
        problemas.append("o texto deve dizer o que a peça 'deve' fazer")
    if req.get("tipo") not in TIPOS:
        problemas.append(f"tipo deve ser um de {', '.join(TIPOS)}")
    if req.get("metodo") not in METODOS:
        problemas.append(f"metodo deve ser um de {', '.join(METODOS)}")
    if not _texto_ok(req.get("criterio")):
        problemas.append("criterio ausente: sem critério o requisito é um desejo, não algo verificável")
    if req.get("natureza_criterio") not in NATUREZAS_CRITERIO:
        problemas.append(f"natureza_criterio deve ser um de {', '.join(NATUREZAS_CRITERIO)}")
    if not _texto_ok(req.get("fonte")):
        problemas.append("fonte ausente: diga de onde vem o critério (medição, decisão do usuário, hipótese...)")

    if _texto_ok(req.get("texto")) and _texto_ok(req.get("criterio")):
        vago = [t.strip() for t in TERMOS_VAGOS if re.search(r"\b" + re.escape(t.strip()), req["texto"].lower())]
        if vago and not re.search(r"\d", req["criterio"]):
            problemas.append(f"o texto usa termo vago ({', '.join(vago)}) e o critério não tem número")

    if req.get("metodo") == "analise":
        problemas += _validar_verificacao(req.get("verificacao"))
    elif "verificacao" in req and req["verificacao"] is not None:
        problemas.append("'verificacao' automática só vale para metodo 'analise'")
    if req.get("metodo") in ("demonstracao", "teste", "inspecao"):
        estado = req.get("estado_manual", "pendente")
        if estado not in ESTADOS_MANUAIS:
            problemas.append(f"estado_manual deve ser um de {', '.join(ESTADOS_MANUAIS)}")
        elif estado != "pendente" and not _texto_ok(req.get("evidencia")):
            problemas.append("requisito verificado ou reprovado à mão precisa de 'evidencia' (o que foi feito e o que se viu)")

    if problemas:
        raise ErroConfiguracao(f"requisito {rotulo}: " + "; ".join(problemas))
    return req


def _validar_verificacao(verificacao):
    if not isinstance(verificacao, dict) or verificacao.get("tipo") not in TIPOS_VERIFICACAO:
        return [f"verificacao.tipo deve ser um de {', '.join(TIPOS_VERIFICACAO)}"]
    faltando = [c for c in TIPOS_VERIFICACAO[verificacao["tipo"]] if c not in verificacao]
    return [f"verificacao '{verificacao['tipo']}' sem os campos: {', '.join(faltando)}"] if faltando else []


def validar_requisitos(dados):
    """Valida o conteúdo de um arquivo .requisitos.json. Ids devem ser únicos. Devolve a lista de requisitos."""
    if not isinstance(dados, dict) or not isinstance(dados.get("requisitos"), list) or not dados["requisitos"]:
        raise ErroConfiguracao("arquivo de requisitos deve ter a chave 'requisitos' com ao menos um item")
    vistos = set()
    for req in dados["requisitos"]:
        validar_requisito(req)
        if req["id"] in vistos:
            raise ErroConfiguracao(f"id de requisito repetido: {req['id']}")
        vistos.add(req["id"])
    return dados["requisitos"]


def pendentes_manuais(requisitos):
    """Requisitos que dependem de inspeção, demonstração ou teste e ainda não foram cumpridos."""
    return [r["id"] for r in requisitos
            if r["metodo"] != "analise" and r.get("estado_manual", "pendente") != "verificado"]
