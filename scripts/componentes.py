"""Catálogo de componentes reais (componentes/*.json) e checagem de plausibilidade.

Um componente é o objeto real que a peça segura, encaixa ou contorna (celular, guidão, cinta). Cada dimensão
carrega valor, unidade, natureza (medido, informado, estimado, hipotese), fonte e data. Valor fora da faixa
plausível (config/projeto.json, componentes.faixas_plausiveis_mm) só é aceito com confirmação explícita do
usuário registrada no próprio arquivo. As faixas são PROVISÓRIAS: servem para pedir confirmação, não para proibir.

Funções de validação são puras; só carregar_* e verificar_modelo leem o disco. Só biblioteca padrão.
"""

import json
import re
from datetime import date
from pathlib import Path

from regras import ErroConfiguracao, Resultado

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "componentes"

NATUREZAS = ("medido", "informado", "estimado", "hipotese")
_NOME = re.compile(r"^[a-z][a-z0-9_]{1,60}$")


def _numero(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _texto(v):
    return isinstance(v, str) and v.strip() != ""


def _data_iso(v):
    try:
        date.fromisoformat(v)
        return True
    except (TypeError, ValueError):
        return False


def validar_faixas(faixas):
    """Confere o dicionário 'categoria.campo' -> [mínimo, máximo] de config/projeto.json."""
    if faixas is None:
        return {}
    if not isinstance(faixas, dict):
        raise ErroConfiguracao("componentes.faixas_plausiveis_mm deve ser um dicionário")
    for chave, faixa in faixas.items():
        if "." not in chave or not (isinstance(faixa, list) and len(faixa) == 2 and all(_numero(x) for x in faixa)
                                    and 0 < faixa[0] < faixa[1]):
            raise ErroConfiguracao(f"faixa inválida para {chave!r}: use 'categoria.campo': [minimo, maximo] positivos")
    return faixas


def avaliar_dimensao(categoria, campo, dimensao, faixas):
    """A dimensão é plausível ou foi confirmada? Devolve Resultado (ok=False bloqueia o ciclo)."""
    rotulo = f"{categoria}.{campo}"
    valor = dimensao.get("valor")
    faixa = (faixas or {}).get(rotulo)
    if faixa is None:
        return Resultado(True, f"{rotulo} = {valor:g} mm (sem faixa plausível definida)")
    minimo, maximo = faixa
    if minimo <= valor <= maximo:
        return Resultado(True, f"{rotulo} = {valor:g} mm dentro da faixa plausível {minimo:g} a {maximo:g} mm")
    if dimensao.get("confirmado") is True and _texto(dimensao.get("confirmacao")):
        return Resultado(True, f"{rotulo} = {valor:g} mm fora da faixa plausível {minimo:g} a {maximo:g} mm, "
                               f"mas confirmado: {dimensao['confirmacao']}")
    return Resultado(False, f"{rotulo} = {valor:g} mm fora da faixa plausível {minimo:g} a {maximo:g} mm: confirme a unidade "
                            "e o valor com o usuário; se estiver correto, registre 'confirmado': true e 'confirmacao' "
                            "(quem, quando) na dimensão")


def validar_componente(comp):
    """Valida a estrutura de um componente. Devolve o próprio dicionário; levanta ErroConfiguracao."""
    if not isinstance(comp, dict):
        raise ErroConfiguracao(f"componente inválido: {comp!r}")
    problemas = []
    if not (isinstance(comp.get("nome"), str) and _NOME.match(comp["nome"])):
        problemas.append("nome deve ter minúsculas, dígitos e sublinhado")
    if not _texto(comp.get("categoria")):
        problemas.append("categoria ausente (ex.: celular, guidao, cinta)")
    if not _texto(comp.get("descricao")):
        problemas.append("descricao ausente")
    dims = comp.get("dimensoes")
    if not isinstance(dims, dict) or not dims:
        problemas.append("dimensoes ausentes")
        dims = {}
    for campo, d in dims.items():
        if not isinstance(d, dict):
            problemas.append(f"dimensão {campo}: deve ser um objeto")
            continue
        if not _numero(d.get("valor")) or d["valor"] <= 0:
            problemas.append(f"dimensão {campo}: 'valor' deve ser número positivo")
        if d.get("unidade") != "mm":
            problemas.append(f"dimensão {campo}: 'unidade' deve ser 'mm'")
        if d.get("natureza") not in NATUREZAS:
            problemas.append(f"dimensão {campo}: 'natureza' deve ser um de {', '.join(NATUREZAS)}")
        if not _texto(d.get("fonte")):
            problemas.append(f"dimensão {campo}: 'fonte' ausente")
        if not _data_iso(d.get("data")):
            problemas.append(f"dimensão {campo}: 'data' deve ser AAAA-MM-DD")
        if "incerteza_mm" in d and d["incerteza_mm"] is not None and (not _numero(d["incerteza_mm"]) or d["incerteza_mm"] < 0):
            problemas.append(f"dimensão {campo}: 'incerteza_mm' deve ser número não negativo")
        if d.get("natureza") == "medido" and not (_texto(d.get("metodo")) and _numero(d.get("incerteza_mm"))):
            problemas.append(f"dimensão {campo}: medida exige 'metodo' e 'incerteza_mm'")
        if "confirmado" in d and not isinstance(d["confirmado"], bool):
            problemas.append(f"dimensão {campo}: 'confirmado' deve ser verdadeiro ou falso")
    zonas = comp.get("zonas_livres", {})
    if not isinstance(zonas, dict):
        problemas.append("zonas_livres deve ser um objeto")
    else:
        for nome, z in zonas.items():
            if not isinstance(z, dict) or z.get("estado") not in ("pendente", "definida"):
                problemas.append(f"zona {nome}: 'estado' deve ser 'pendente' ou 'definida'")
            elif z["estado"] == "pendente" and not _texto(z.get("motivo")):
                problemas.append(f"zona {nome}: zona pendente exige 'motivo'")
            elif z["estado"] == "definida" and not (isinstance(z.get("caixa"), list) and len(z["caixa"]) == 6
                                                     and all(_numero(x) for x in z["caixa"])):
                problemas.append(f"zona {nome}: zona definida exige 'caixa' [x0,y0,z0,x1,y1,z1] em mm, "
                                 "relativa ao canto mínimo do componente")
    if problemas:
        raise ErroConfiguracao(f"componente {comp.get('nome', '?')}: " + "; ".join(problemas))
    return comp


def avaliar_componente(comp, faixas):
    """Aplica a plausibilidade a todas as dimensões. Devolve lista de (rotulo, Resultado)."""
    return [(f"{comp['categoria']}.{campo}", avaliar_dimensao(comp["categoria"], campo, d, faixas))
            for campo, d in comp["dimensoes"].items()]


def avisos_do_componente(comp):
    """Coisas que o usuário precisa saber: dimensões não medidas e zonas pendentes."""
    avisos = []
    for campo, d in comp["dimensoes"].items():
        if d["natureza"] != "medido":
            avisos.append(f"{comp['nome']}.{campo} = {d['valor']:g} mm é '{d['natureza']}', não medido no objeto real")
    for nome, z in comp.get("zonas_livres", {}).items():
        if z["estado"] == "pendente":
            avisos.append(f"{comp['nome']}: zona livre '{nome}' pendente ({z['motivo']})")
    return avisos


def carregar_catalogo(pasta=PASTA):
    """Lê e valida todos os componentes. Devolve {nome: componente}. O nome do arquivo deve ser o nome do componente."""
    catalogo = {}
    for arquivo in sorted(Path(pasta).glob("*.json")):
        if arquivo.name == "vinculos.json":
            continue
        try:
            comp = json.loads(arquivo.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as erro:
            raise ErroConfiguracao(f"componente ilegível {arquivo.name}: {erro}") from erro
        validar_componente(comp)
        if comp["nome"] != arquivo.stem:
            raise ErroConfiguracao(f"{arquivo.name}: o nome do componente ({comp['nome']}) deve ser o do arquivo")
        catalogo[comp["nome"]] = comp
    return catalogo


def carregar_vinculos(pasta=PASTA):
    """componentes/vinculos.json: {modelo: {variavel_scad: 'componente.dimensao'}}."""
    arquivo = Path(pasta) / "vinculos.json"
    if not arquivo.exists():
        return {}
    try:
        dados = json.loads(arquivo.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as erro:
        raise ErroConfiguracao(f"vinculos.json ilegível: {erro}") from erro
    if not isinstance(dados, dict):
        raise ErroConfiguracao("vinculos.json deve ser um objeto {modelo: {variavel: 'componente.dimensao'}}")
    return dados


def valores_padrao_scad(texto):
    """Valores numéricos literais definidos no nível superior de um .scad (`nome = 12.5;`)."""
    valores = {}
    for linha in texto.splitlines():
        m = re.match(r"^([a-zA-Z_]\w*)\s*=\s*(-?\d+(?:\.\d+)?)\s*;", linha)
        if m:
            valores[m.group(1)] = float(m.group(2))
    return valores


def conferir_vinculos(vinculos_do_modelo, texto_scad, catalogo, tolerancia=1e-9):
    """O valor padrão do .scad é o do catálogo? Fonte única de verdade: divergência é falha."""
    padrao = valores_padrao_scad(texto_scad)
    resultados = []
    for variavel, ref in vinculos_do_modelo.items():
        comp_nome, _, campo = ref.partition(".")
        comp = catalogo.get(comp_nome)
        if comp is None or campo not in comp["dimensoes"]:
            resultados.append((variavel, Resultado(False, f"vínculo {variavel} -> {ref}: componente ou dimensão inexistente")))
            continue
        esperado = comp["dimensoes"][campo]["valor"]
        if variavel not in padrao:
            resultados.append((variavel, Resultado(False, f"{variavel} não tem valor numérico literal no .scad")))
        elif abs(padrao[variavel] - esperado) > tolerancia:
            resultados.append((variavel, Resultado(False, f"{variavel} = {padrao[variavel]:g} no .scad, mas {ref} = {esperado:g} "
                                                          "no catálogo: use uma só fonte")))
        else:
            resultados.append((variavel, Resultado(True, f"{variavel} = {esperado:g} confere com {ref}")))
    return resultados


def verificar_modelo(modelo, faixas, raiz=RAIZ):
    """Verificações do catálogo para o ciclo. Devolve (resultados, avisos); só reprova o que é falha real."""
    pasta = raiz / "componentes"
    vinculos = carregar_vinculos(pasta).get(modelo)
    if not vinculos:
        return [], []
    catalogo = carregar_catalogo(pasta)
    usados = sorted({ref.partition(".")[0] for ref in vinculos.values()})
    resultados, avisos = [], []
    for nome in usados:
        if nome not in catalogo:
            resultados.append((nome, Resultado(False, f"componente {nome} do vínculo não existe no catálogo")))
            continue
        resultados += avaliar_componente(catalogo[nome], faixas)
        avisos += avisos_do_componente(catalogo[nome])
    scad = (raiz / "modelos" / f"{modelo}.scad").read_text(encoding="utf-8")
    resultados += conferir_vinculos(vinculos, scad, catalogo)
    return resultados, avisos
