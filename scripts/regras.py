"""Regras de verificação do ciclo de modelagem 3D.

Funções puras: não dependem do OpenSCAD, do disco nem de framework. Todos os limites
chegam por parâmetro (vêm de config/projeto.json), nunca como número fixo aqui.
"""

from dataclasses import dataclass


class ErroConfiguracao(ValueError):
    """Configuração ausente ou inválida."""


@dataclass(frozen=True)
class Resultado:
    ok: bool
    mensagem: str


def validar_configuracao(cfg):
    """Confere a estrutura mínima de config/projeto.json e devolve o próprio dicionário."""
    try:
        volume = cfg["impressora"]["volume_mm"]
        parede = cfg["regras"]["parede_minima_mm"]
        tolerancia = cfg["regras"]["tolerancia_mm"]
        angulo = cfg["regras"]["angulo_balanco_max_graus"]
        area_tolerada = cfg["regras"]["balanco_area_tolerada_mm2"]
        cfg["openscad"]["executavel"]
        cfg["openscad"]["motor_padrao"]
    except (KeyError, TypeError) as erro:
        raise ErroConfiguracao(f"configuração incompleta: falta {erro}") from erro
    if len(volume) != 3 or any(v <= 0 for v in volume):
        raise ErroConfiguracao("volume_mm deve ter 3 valores positivos")
    if parede <= 0 or tolerancia < 0:
        raise ErroConfiguracao("parede_minima_mm deve ser positiva e tolerancia_mm não negativa")
    tombamento = cfg["regras"].get("angulo_tombamento_min_graus")
    if tombamento is not None and not 0 < tombamento < 90:
        raise ErroConfiguracao("angulo_tombamento_min_graus deve estar entre 0 e 90")
    camada_cor = cfg["regras"].get("camada_cor_min_mm")
    if camada_cor is not None and camada_cor <= 0:
        raise ErroConfiguracao("camada_cor_min_mm deve ser positiva")
    if not 0 < angulo < 90 or area_tolerada < 0:
        raise ErroConfiguracao("angulo_balanco_max_graus deve estar entre 0 e 90 e balanco_area_tolerada_mm2 não pode ser negativa")
    if cfg["openscad"]["motor_padrao"] not in ("manifold", "cgal"):
        raise ErroConfiguracao("motor_padrao deve ser 'manifold' ou 'cgal'")
    if "folgas_encaixe_mm" in cfg["regras"]:
        validar_folgas_encaixe(cfg["regras"]["folgas_encaixe_mm"])
    if "maturidade" in cfg:
        validar_tabela_produto_minimo(cfg["maturidade"].get("produto_minimo"))
    if "espacial" in cfg:
        for chave in ("tolerancia_interseccao_mm3", "passo_maximo_mm", "passo_maximo_graus"):
            valor = cfg["espacial"].get(chave)
            if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor <= 0:
                raise ErroConfiguracao(f"espacial.{chave} deve ser um número positivo")
    return cfg


TIPOS_DE_ENCAIXE = ("press", "close", "slide", "loose")


def validar_folgas_encaixe(tabela):
    """Tabela de folgas diametrais por tipo de encaixe: quatro tipos, números positivos e em ordem crescente (press < close < slide < loose)."""
    if not isinstance(tabela, dict) or set(tabela) != set(TIPOS_DE_ENCAIXE):
        raise ErroConfiguracao(f"regras.folgas_encaixe_mm deve ter exatamente as chaves {', '.join(TIPOS_DE_ENCAIXE)}")
    valores = []
    for tipo in TIPOS_DE_ENCAIXE:
        v = tabela[tipo]
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0:
            raise ErroConfiguracao(f"regras.folgas_encaixe_mm.{tipo} deve ser um número positivo (mm)")
        valores.append(v)
    if valores != sorted(valores) or len(set(valores)) != len(valores):
        raise ErroConfiguracao("regras.folgas_encaixe_mm deve crescer na ordem press < close < slide < loose")
    return tabela


def normalizar_esperado(valor):
    """Interpreta a entrada de um arquivo .esperado.json para uma parte.

    Aceita a lista [x, y, z] (peça imprimível) ou {"medidas": [x, y, z], "imprimivel": false}
    para vistas de conferência, como a peça montada, que não vão para a impressora.
    Devolve (medidas, imprimivel).
    """
    if isinstance(valor, (list, tuple)):
        medidas, imprimivel = list(valor), True
    elif isinstance(valor, dict):
        if "medidas" not in valor:
            raise ErroConfiguracao("entrada esperada sem o campo 'medidas'")
        medidas, imprimivel = list(valor["medidas"]), valor.get("imprimivel", True)
        if not isinstance(imprimivel, bool):
            raise ErroConfiguracao("'imprimivel' deve ser verdadeiro ou falso")
    else:
        raise ErroConfiguracao(f"entrada esperada inválida: {valor!r}")
    if len(medidas) != 3:
        raise ErroConfiguracao("medidas esperadas precisam ter 3 valores")
    return medidas, imprimivel


def estabilidade_aceitavel(angulo_graus, minimo_graus):
    """A peça em pé resiste a um tombamento de pelo menos `minimo_graus`? Igualdade é aceita."""
    if angulo_graus is None or minimo_graus is None or minimo_graus <= 0:
        return Resultado(False, f"dados de estabilidade inválidos: ângulo {angulo_graus}, mínimo {minimo_graus}")
    if angulo_graus <= 0:
        return Resultado(False, "a peça tomba sozinha em pé: o centro de massa cai fora da base de apoio")
    if angulo_graus < minimo_graus:
        return Resultado(False, f"pouco estável em pé: tomba com {angulo_graus:.1f} graus de inclinação (mínimo {minimo_graus:g}); "
                                "aumente a espessura ou a base")
    return Resultado(True, f"estável em pé (tomba só com {angulo_graus:.1f} graus)")


def em_pe_esperado(valor):
    """A parte deve ser verificada como peça em pé? (campo "em_pe": true no .esperado.json)"""
    if isinstance(valor, dict) and "em_pe" in valor:
        if not isinstance(valor["em_pe"], bool):
            raise ErroConfiguracao("'em_pe' deve ser verdadeiro ou falso")
        return valor["em_pe"]
    return False


def camada_de_cor_esperada(valor):
    """A parte é uma camada de cor de arte extrudada? (campo "camada_de_cor": true no .esperado.json)"""
    if isinstance(valor, dict) and "camada_de_cor" in valor:
        if not isinstance(valor["camada_de_cor"], bool):
            raise ErroConfiguracao("'camada_de_cor' deve ser verdadeiro ou falso")
        return valor["camada_de_cor"]
    return False


def camada_de_cor_aceitavel(espessura_mm, minimo_mm):
    """A camada de cor tem espessura para ser impressa e vista? Igualdade ao mínimo é aceita."""
    if espessura_mm is None or minimo_mm is None or minimo_mm <= 0:
        return Resultado(False, f"dados de camada inválidos: espessura {espessura_mm}, mínimo {minimo_mm}")
    if espessura_mm < minimo_mm:
        return Resultado(False, f"camada de cor com {espessura_mm:g} mm, abaixo do mínimo de {minimo_mm:g} mm; "
                                "aumente a espessura ou a cor some na peça")
    return Resultado(True, f"camada de cor com {espessura_mm:g} mm (mínimo {minimo_mm:g})")


def soma_de_partes_esperada(valor):
    """Lista de partes cujos volumes devem somar o volume desta (campo "soma_de_partes"), ou None."""
    if isinstance(valor, dict) and "soma_de_partes" in valor:
        partes = valor["soma_de_partes"]
        if not isinstance(partes, list) or len(partes) < 2 or not all(isinstance(p, str) for p in partes):
            raise ErroConfiguracao("'soma_de_partes' deve ser uma lista com pelo menos 2 nomes de parte")
        return partes
    return None


def sem_interferencia(volume_montado, volumes_partes, tolerancia_relativa=1e-4):
    """O volume da peça montada é a soma dos volumes das partes? Menor que a soma = as partes se sobrepõem."""
    soma = sum(volumes_partes)
    if soma <= 0 or volume_montado is None or tolerancia_relativa < 0:
        return Resultado(False, f"volumes inválidos: montado {volume_montado}, partes {volumes_partes}")
    razao = volume_montado / soma
    if abs(razao - 1) > tolerancia_relativa:
        return Resultado(False, f"as partes interferem entre si: montado tem {volume_montado:g} mm3 e as partes somam {soma:g} mm3")
    return Resultado(True, "partes sem interferência (volume montado = soma das partes)")


def resolver_conjunto(nome, versionados, locais):
    """Parâmetros de um conjunto, juntando o arquivo versionado e o local (fora do Git).

    Um conjunto local pode ter a chave "_base" com o nome de um conjunto versionado: herda os valores dele e os
    sobrescreve. Assim os dados pessoais (por exemplo, nomes de familiares) ficam só no arquivo local.
    Levanta ErroConfiguracao se o conjunto ou a base não existirem.
    """
    if nome in locais:
        conjunto = dict(locais[nome])
        base = conjunto.pop("_base", None)
        if base is None:
            return conjunto
        if base not in versionados:
            raise ErroConfiguracao(f"conjunto local '{nome}' usa a base '{base}', que não existe entre os versionados")
        return {**versionados[base], **conjunto}
    if nome in versionados:
        return dict(versionados[nome])
    disponiveis = sorted({*versionados, *locais})
    raise ErroConfiguracao(f"conjunto '{nome}' não existe; disponíveis: {', '.join(disponiveis) or 'nenhum'}")


def componentes_esperados(valor):
    """Número de peças separadas esperado para uma parte, ou None se o arquivo não declara."""
    if isinstance(valor, dict) and "componentes" in valor:
        n = valor["componentes"]
        if isinstance(n, bool) or not isinstance(n, int) or n < 1:
            raise ErroConfiguracao(f"'componentes' deve ser um inteiro maior ou igual a 1, recebido {n!r}")
        return n
    return None


def componentes_conferem(obtido, esperado):
    if obtido != esperado:
        return Resultado(False, f"{obtido} peça(s) separada(s), esperado {esperado}"
                                + ("; as letras não se fundiram (reduza o espaçamento)" if esperado == 1 and obtido > 1 else ""))
    return Resultado(True, f"{obtido} peça(s), como esperado")


def malha_fechada(topologia):
    """A malha é um sólido fechado? (sem arestas abertas nem arestas em mais de 2 faces)"""
    if topologia["arestas_abertas"] or topologia["arestas_nao_manifold"]:
        return Resultado(False, f"malha não fechada: {topologia['arestas_abertas']} arestas abertas e "
                                f"{topologia['arestas_nao_manifold']} não-manifold")
    return Resultado(True, "malha fechada")


def cabe_no_volume(dimensoes, volume):
    """A peça (x, y, z) cabe no volume de impressão? Igualdade ao limite é aceita."""
    if len(dimensoes) != 3 or any(d is None or d < 0 for d in dimensoes):
        return Resultado(False, f"dimensões inválidas: {dimensoes}")
    excedidas = [
        f"{eixo}={d:g} > {limite:g}"
        for eixo, d, limite in zip("XYZ", dimensoes, volume)
        if d > limite
    ]
    if excedidas:
        return Resultado(False, "excede o volume de impressão: " + ", ".join(excedidas))
    return Resultado(True, "cabe no volume de impressão")


def balanco_aceitavel(area_mm2, tolerada_mm2, angulo_graus):
    """A área em balanço (faces suspensas mais inclinadas que o limite) está dentro do tolerado?"""
    if area_mm2 is None or area_mm2 < 0:
        return Resultado(False, f"área em balanço inválida: {area_mm2}")
    if area_mm2 > tolerada_mm2:
        return Resultado(False, f"{area_mm2:.1f} mm2 de faces suspensas além de {angulo_graus:g} graus (tolerado {tolerada_mm2:g} mm2); "
                                "a peça provavelmente pede suporte ou outra orientação")
    return Resultado(True, "sem faces suspensas além do limite")


def avaliar_analise(topologia, dimensoes_mm, volume_impressora, balanco_mm2, balanco_tolerado_mm2,
                    angulo_graus, aviso_unidade=None):
    """Classifica o resultado da análise de um STL externo em erros (bloqueiam) e avisos (informam).

    Erros: sem triângulos, malha aberta, arestas em mais de 2 faces, peça maior que o volume.
    Avisos: várias peças separadas, faces suspensas além do limite, unidade suspeita.
    """
    erros, avisos = [], []
    if topologia["triangulos_validos"] == 0:
        erros.append("a malha não tem triângulos válidos")
    if topologia["arestas_abertas"] > 0:
        erros.append(f"malha aberta: {topologia['arestas_abertas']} arestas sem par (não é um sólido fechado; repare antes de fatiar)")
    if topologia["arestas_nao_manifold"] > 0:
        erros.append(f"{topologia['arestas_nao_manifold']} arestas compartilhadas por mais de 2 faces (geometria não-manifold)")
    cabe = cabe_no_volume(dimensoes_mm, volume_impressora)
    if not cabe.ok:
        erros.append(cabe.mensagem)
    if topologia["componentes"] > 1:
        avisos.append(f"{topologia['componentes']} peças separadas no mesmo arquivo (pode ser intencional; confira)")
    balanco = balanco_aceitavel(balanco_mm2, balanco_tolerado_mm2, angulo_graus)
    if not balanco.ok:
        avisos.append(balanco.mensagem)
    if aviso_unidade:
        avisos.append(aviso_unidade)
    return {"ok": not erros, "erros": erros, "avisos": avisos}


def parede_valida(parede_mm, minima_mm):
    """A parede restante atende ao mínimo adotado? Igualdade é aceita."""
    if parede_mm is None or parede_mm < 0:
        return Resultado(False, f"parede inválida: {parede_mm}")
    if parede_mm < minima_mm:
        return Resultado(False, f"parede de {parede_mm:g} mm abaixo do mínimo de {minima_mm:g} mm")
    return Resultado(True, "parede dentro do mínimo")


def dimensoes_conferem(medidas, esperadas, tolerancia):
    """Compara medidas com esperadas; um valor esperado None não é verificado."""
    if len(medidas) != 3 or len(esperadas) != 3:
        return Resultado(False, "medidas e esperadas precisam ter 3 valores")
    if tolerancia < 0:
        return Resultado(False, "tolerância não pode ser negativa")
    divergentes = [
        f"{eixo}: medido {m:g}, esperado {e:g}"
        for eixo, m, e in zip("XYZ", medidas, esperadas)
        if e is not None and abs(m - e) > tolerancia
    ]
    if divergentes:
        return Resultado(False, "medidas divergem do esperado (" + "; ".join(divergentes) + ")")
    return Resultado(True, "medidas conferem")


def motores_equivalentes(dim_a, dim_b, tolerancia):
    """Dois motores devem gerar a mesma caixa envolvente dentro da tolerância."""
    return dimensoes_conferem(dim_a, dim_b, tolerancia)


# ---------------------------------------------------------------------------------------------------------------
# Maturidade e criticidade da peça (fase F0 do estudo de uso e viabilidade, 24/09/2026)
# A escada M0 a M5 e os níveis C0 a C3 são proposta do projeto, não de norma. Os níveis mínimos para chamar uma
# peça de "produto" ficam em config/projeto.json (maturidade.produto_minimo), nunca aqui.
# ---------------------------------------------------------------------------------------------------------------

MATURIDADES = {
    "M0": "ideia",
    "M1": "conceito",
    "M2": "rascunho geométrico",
    "M3": "conceito verificado",
    "M4": "protótipo testado",
    "M5": "validado em uso",
}
CRITICIDADES = ("C0", "C1", "C2", "C3")
APRESENTACOES = ("rascunho", "conceito", "prototipo", "produto")
ORIGENS_DA_IDEIA = ("rascunho_do_autor", "imagem_de_ia", "descricao", "proprio", "catalogo")


def validar_tabela_produto_minimo(tabela):
    """Confere que a tabela de config diz, para cada criticidade, o nível mínimo para chamar de produto."""
    if not isinstance(tabela, dict) or set(tabela) != set(CRITICIDADES):
        raise ErroConfiguracao(f"maturidade.produto_minimo deve ter exatamente as chaves {', '.join(CRITICIDADES)}")
    for criticidade, nivel in tabela.items():
        if nivel not in MATURIDADES:
            raise ErroConfiguracao(f"maturidade.produto_minimo.{criticidade}: nível inválido {nivel!r}")
    return tabela


def normalizar_meta(valor):
    """Interpreta params/<modelo>.meta.json: {"maturidade": "M2", "criticidade": "C1", "apresentado_como": "rascunho"}.

    'apresentado_como' é opcional (padrão: 'rascunho'). Devolve um dicionário novo, sem alterar a entrada.
    """
    if not isinstance(valor, dict):
        raise ErroConfiguracao(f"meta inválida: {valor!r}")
    faltando = [c for c in ("maturidade", "criticidade") if c not in valor]
    if faltando:
        raise ErroConfiguracao(f"meta sem os campos: {', '.join(faltando)}")
    if valor["maturidade"] not in MATURIDADES:
        raise ErroConfiguracao(f"maturidade inválida {valor['maturidade']!r}; use {', '.join(MATURIDADES)}")
    if valor["criticidade"] not in CRITICIDADES:
        raise ErroConfiguracao(f"criticidade inválida {valor['criticidade']!r}; use {', '.join(CRITICIDADES)}")
    apresentado = valor.get("apresentado_como", "rascunho")
    if apresentado not in APRESENTACOES:
        raise ErroConfiguracao(f"apresentado_como inválido {apresentado!r}; use {', '.join(APRESENTACOES)}")
    origem = valor.get("origem_da_ideia")
    if origem is not None and origem not in ORIGENS_DA_IDEIA:
        raise ErroConfiguracao(f"origem_da_ideia inválida {origem!r}; use {', '.join(ORIGENS_DA_IDEIA)}")
    referencias = valor.get("referencias", [])
    if not isinstance(referencias, list) or any(not isinstance(x, str) or not x.strip() for x in referencias):
        raise ErroConfiguracao("'referencias' deve ser uma lista de nomes de notas arquivadas em Referências")
    if origem in ("rascunho_do_autor", "imagem_de_ia") and not referencias:
        raise ErroConfiguracao(f"origem_da_ideia '{origem}' exige 'referencias': arquive o rascunho ou a imagem no cofre "
                               "(scripts/referencias.py) e cite a nota")
    if origem in ("rascunho_do_autor", "imagem_de_ia") and int(valor["maturidade"][1]) >= 3:
        _exigir_fidelidade(valor, origem)
    return {**valor, "apresentado_como": apresentado}


RESULTADOS_DE_FIDELIDADE = ("aprovada", "ajustar", "voltar")


def _exigir_fidelidade(valor, origem):
    """Portão de design: peça que nasce de rascunho ou imagem só passa de M2 depois de comparada com a referência.

    Nasceu do letreiro FAMÍLIA v2 (25/09/2026): passou em todas as verificações físicas e o usuário o achou abaixo do que
    imaginava, porque a comparação com a referência e as alternativas foram puladas. Exige: pelo menos 2 alternativas geradas,
    a prancha comparativa e o resultado do checklist de fidelidade preenchido com o usuário, e resultado 'aprovada'.
    """
    fid = valor.get("fidelidade")
    base = (f"maturidade {valor['maturidade']} com origem_da_ideia '{origem}' exige o bloco 'fidelidade' "
            "(skill ideia-para-peca-3d, etapas 4 e 6)")
    if not isinstance(fid, dict):
        raise ErroConfiguracao(base + ": {'alternativas': n, 'prancha': arquivo, 'checklist': nota, 'resultado': 'aprovada'}")
    alternativas = fid.get("alternativas")
    if not (isinstance(alternativas, int) and not isinstance(alternativas, bool) and alternativas >= 2):
        raise ErroConfiguracao(base + ": 'alternativas' deve ser um inteiro >= 2 (variantes geradas e comparadas)")
    for campo in ("prancha", "checklist"):
        if not (isinstance(fid.get(campo), str) and fid[campo].strip()):
            raise ErroConfiguracao(base + f": '{campo}' ausente (arquivo da prancha comparativa; nota do checklist preenchido)")
    if fid.get("resultado") not in RESULTADOS_DE_FIDELIDADE:
        raise ErroConfiguracao(base + f": 'resultado' deve ser um de {', '.join(RESULTADOS_DE_FIDELIDADE)}")
    if fid["resultado"] != "aprovada":
        raise ErroConfiguracao(base + f": resultado '{fid['resultado']}' não libera M3 ou acima; ajuste o design e refaça a comparação")


def rotulo_permitido(meta, produto_minimo):
    """A peça pode ser apresentada como 'produto'? Só se a maturidade atingir o mínimo da sua criticidade."""
    meta = normalizar_meta(meta)
    rotulo = f"{meta['maturidade']} ({MATURIDADES[meta['maturidade']]}), criticidade {meta['criticidade']}"
    if meta["apresentado_como"] != "produto":
        return Resultado(True, rotulo)
    exigido = produto_minimo[meta["criticidade"]]
    if int(meta["maturidade"][1]) < int(exigido[1]):
        return Resultado(False, f"apresentada como produto com maturidade {meta['maturidade']}; para criticidade "
                                f"{meta['criticidade']} o mínimo é {exigido} ({MATURIDADES[exigido]}). Use 'rascunho', "
                                "'conceito' ou 'prototipo' até cumprir esse nível")
    return Resultado(True, rotulo)
