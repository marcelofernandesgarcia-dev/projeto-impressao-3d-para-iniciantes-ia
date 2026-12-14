"""Tradutor didático de reprovações do ciclo.py para iniciantes na Bambu Lab A1 mini.

Módulo puro: lê limites de um dicionário de configuração (config/projeto.json)
e traduz mensagens técnicas em 3 partes fixas:
1. o_que_aconteceu (impacto físico na impressora)
2. como_resolver (orientação prática)
3. autocorrecao (campo, valor seguro e rótulo de botão, quando aplicável)
"""

import re


def _numero_antes_de_mm(texto):
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*mm", texto)
    if not m:
        return None
    return float(m.group(1).replace(",", "."))


def traduzir_falha(mensagem, cfg):
    """Traduz uma string de falha do ciclo.py para estrutura didática em 3 partes."""
    texto = str(mensagem or "").strip()
    lower = texto.lower()
    regras_cfg = cfg.get("regras", {})
    volume_cfg = cfg.get("impressora", {}).get("volume_mm", [180, 180, 180])
    parede_min = regras_cfg.get("parede_minima_mm", 1.2)
    camada_min = regras_cfg.get("camada_cor_min_mm", 0.8)
    angulo_max = regras_cfg.get("angulo_balanco_max_graus", 45)
    tombamento_min = regras_cfg.get("angulo_tombamento_min_graus", 15)

    # 1. Parede ou filete fino
    if "parede" in lower or "filete" in lower or "espessura" in lower and "camada" not in lower:
        valor = _numero_antes_de_mm(texto)
        detalhe_val = f" ({valor:g} mm)" if valor is not None else ""
        return {
            "regra": "parede_minima",
            "o_que_aconteceu": (
                f"A parede/filete ficou muito fina{detalhe_val}. Com o bico padrão de 0.4 mm da A1 mini, "
                "paredes finas demais podem falhar na impressão, perder resistência ou quebrar ao soltar da mesa."
            ),
            "como_resolver": f"Aumente a espessura da parede ou filete para pelo menos {parede_min:g} mm.",
            "autocorrecao": {
                "campo": "parede_mm",
                "valor": parede_min,
                "rotulo": f"Corrigir para {parede_min:g} mm e Revalidar",
            },
            "mensagem_original": texto,
        }

    # 2. Camada de cor fina
    if "camada de cor" in lower or "camada_cor" in lower or "relevo" in lower:
        valor = _numero_antes_de_mm(texto)
        detalhe_val = f" ({valor:g} mm)" if valor is not None else ""
        return {
            "regra": "camada_cor",
            "o_que_aconteceu": (
                f"A camada de cor ou relevo está muito baixa{detalhe_val}. Em camadas de 0.20 mm, "
                "a cor de fundo pode transparecer ou o detalhe sumir na peça impressa."
            ),
            "como_resolver": f"Aumente a altura do relevo/camada de cor para pelo menos {camada_min:g} mm (4 camadas de 0.20 mm).",
            "autocorrecao": {
                "campo": "altura_relevo",
                "valor": camada_min,
                "rotulo": f"Corrigir para {camada_min:g} mm e Revalidar",
            },
            "mensagem_original": texto,
        }

    # 3. Volume da impressora
    if "volume" in lower or "excede" in lower or "cabe_no_volume" in lower:
        lim_x, lim_y, lim_z = volume_cfg
        return {
            "regra": "volume_impressora",
            "o_que_aconteceu": (
                f"A peça ultrapassou a área útil da Bambu Lab A1 mini ({lim_x}×{lim_y}×{lim_z} mm). "
                "O fatiador não conseguirá posicionar o modelo inteiro na mesa."
            ),
            "como_resolver": f"Reduza as dimensões para caber dentro de {lim_x}×{lim_y}×{lim_z} mm ou divida a peça em módulos.",
            "autocorrecao": {
                "campo": "comprimento",
                "valor": min(lim_x, lim_y),
                "rotulo": f"Ajustar limite para {min(lim_x, lim_y):g} mm e Revalidar",
            },
            "mensagem_original": texto,
        }

    # 4. Balanço (overhang > 45 graus)
    if "balanco" in lower or "balanço" in lower or "faces suspensas" in lower:
        return {
            "regra": "balanco",
            "o_que_aconteceu": (
                f"Há trechos inclinados acima de {angulo_max:g}° sem apoio por baixo. "
                "O filamento derretido pode cair ou ficar áspero (fio solto) durante a impressão."
            ),
            "como_resolver": (
                "Gire a peça para apoiar a maior face plana na mesa ou ative suportes no Bambu Studio."
            ),
            "autocorrecao": None,
            "mensagem_original": texto,
        }

    # 5. Estabilidade em pé
    if "estabilidade" in lower or "tomba" in lower:
        return {
            "regra": "estabilidade",
            "o_que_aconteceu": (
                f"A peça em pé ficou com base estreita (tomba abaixo de {tombamento_min:g}°). "
                "Durante o movimento rápido da mesa da A1 mini, ela pode soltar ou cair."
            ),
            "como_resolver": "Aumente a largura da base, imprima deitada ou ative Brim no Bambu Studio.",
            "autocorrecao": None,
            "mensagem_original": texto,
        }

    # 6. Medidas divergentes
    if "medidas" in lower:
        return {
            "regra": "medidas",
            "o_que_aconteceu": (
                "As dimensões finais geradas diferem do esperado para este conjunto de parâmetros."
            ),
            "como_resolver": "Confira se o parâmetro alterado mudou o tamanho externo além do previsto.",
            "autocorrecao": None,
            "mensagem_original": texto,
        }

    # 7. Malha aberta / não-manifold
    if "malha" in lower or "arestas abertas" in lower or "nao_manifold" in lower:
        return {
            "regra": "malha",
            "o_que_aconteceu": (
                "O sólido 3D tem furos ou faces invertidas na malha. O fatiador pode preencher errado ou ignorar partes."
            ),
            "como_resolver": "Revise uniões/diferenças no modelo para garantir sólido fechado (sem faces coplanares).",
            "autocorrecao": None,
            "mensagem_original": texto,
        }

    # 7. Peças separadas (ex.: letras soltas)
    if "peça(s) separada" in lower or "pecas" in lower:
        return {
            "regra": "pecas",
            "o_que_aconteceu": (
                "Partes do modelo ficaram desconectadas (flutuando). Ao imprimir, as peças soltas podem se mover na mesa."
            ),
            "como_resolver": "Aproxime os elementos ou adicione uma base unindo todas as partes.",
            "autocorrecao": None,
            "mensagem_original": texto,
        }

    # 8. Medidas divergentes
    if "medidas" in lower:
        return {
            "regra": "medidas",
            "o_que_aconteceu": (
                "As dimensões finais geradas diferem do esperado para este conjunto de parâmetros."
            ),
            "como_resolver": "Confira se o parâmetro alterado mudou o tamanho externo além do previsto.",
            "autocorrecao": None,
            "mensagem_original": texto,
        }

    # Genérico
    return {
        "regra": "generico",
        "o_que_aconteceu": "A verificação encontrou uma inconsistência geométrica ou de regra nesta peça.",
        "como_resolver": f"Revise os parâmetros informados. Detalhe técnico: {texto}",
        "autocorrecao": None,
        "mensagem_original": texto,
    }


def traduzir_lista_falhas(falhas, cfg):
    """Traduz uma lista de mensagens de falha."""
    return [traduzir_falha(f, cfg) for f in (falhas or [])]
