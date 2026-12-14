"""Gerador do Cartão de Pré-voo para Bambu Lab A1 mini.

Módulo puro: calcula a camada exata de pausa para troca de cor, recomenda
perfis de fatiamento por objetivo e monta o passo a passo no Bambu Studio.
"""

PERFIS_OBJETIVO = {
    "rapida": {
        "id": "rapida",
        "nome": "Rápida / Rascunho",
        "altura_camada_mm": 0.24,
        "paredes": 2,
        "preenchimento": "10% Grid",
        "descricao": "Menor tempo de impressão para validar tamanho e forma.",
    },
    "equilibrada": {
        "id": "equilibrada",
        "nome": "Uso Diário / Equilibrada",
        "altura_camada_mm": 0.20,
        "paredes": 3,
        "preenchimento": "15% Gyroid",
        "descricao": "Padrão recomendado: bom equilíbrio entre força, tempo e acabamento.",
    },
    "resistente": {
        "id": "resistente",
        "nome": "Resistente / Funcional",
        "altura_camada_mm": 0.20,
        "paredes": 5,
        "preenchimento": "30% Gyroid",
        "descricao": "Mais paredes e preenchimento para suportes e peças sob esforço.",
    },
    "fino": {
        "id": "fino",
        "nome": "Acabamento Fino / Relevo",
        "altura_camada_mm": 0.16,
        "paredes": 3,
        "preenchimento": "15% Gyroid",
        "descricao": "Camadas mais baixas para textos nítidos e curvas suaves.",
    },
}


def calcular_camada_pausa(altura_troca_mm, altura_camada_mm=0.20):
    """Calcula a camada de pausa no Bambu Studio para troca de cor.

    Exemplo: troca em 2.4 mm com camada de 0.20 mm -> camada 12.
    """
    if altura_troca_mm is None or altura_troca_mm <= 0:
        raise ValueError("altura_troca_mm deve ser positiva")
    if altura_camada_mm is None or altura_camada_mm <= 0:
        raise ValueError("altura_camada_mm deve ser positiva")
    camada = int(round(altura_troca_mm / altura_camada_mm))
    return max(1, camada)


def obter_perfil_objetivo(perfil_id="equilibrada"):
    """Retorna o perfil de fatiamento correspondente ao objetivo da peça."""
    if perfil_id not in PERFIS_OBJETIVO:
        return dict(PERFIS_OBJETIVO["equilibrada"])
    return dict(PERFIS_OBJETIVO[perfil_id])


def gerar_cartao_preflight(
    modelo,
    medidas_mm,
    balanco_mm2,
    cfg,
    altura_troca_mm=None,
    altura_camada_mm=None,
    perfil_objetivo="equilibrada",
):
    """Gera o dicionário estruturado do Cartão de Pré-voo da A1 mini."""
    impressora = cfg.get("impressora", {}).get("nome", "Bambu Lab A1 mini")
    area_tolerada = cfg.get("regras", {}).get("balanco_area_tolerada_mm2", 1.0)
    precisa_suporte = bool(balanco_mm2 is not None and balanco_mm2 > area_tolerada)

    perfil = obter_perfil_objetivo(perfil_objetivo)
    camada_efetiva = float(altura_camada_mm) if altura_camada_mm not in (None, "", 0) else perfil["altura_camada_mm"]

    pausa_cor = None
    if altura_troca_mm is not None and altura_troca_mm > 0:
        camada = calcular_camada_pausa(altura_troca_mm, camada_efetiva)
        pausa_cor = {
            "altura_mm": round(float(altura_troca_mm), 2),
            "altura_camada_mm": round(camada_efetiva, 2),
            "camada": camada,
            "instrucao": (
                f"Troca de cor em {altura_troca_mm:g} mm -> Inserir Pause na camada {camada} "
                f"do Bambu Studio (altura de camada {camada_efetiva:.2f} mm)."
            ),
        }

    passo_a_passo_bambu = [
        f"1. Em Plate Type, selecione Textured PEI Plate e confirme a impressora {impressora}.",
        f"2. Em Quality > Layer height, use {camada_efetiva:.2f} mm ({perfil['nome']}).",
        f"3. Em Strength, ajuste Wall loops para {perfil['paredes']} e Sparse infill para {perfil['preenchimento']}.",
        (
            "4. Em Support, ative Enable support (Tree auto) por causa das áreas em balanço."
            if precisa_suporte
            else "4. Em Support, deixe Enable support desmarcado (peça sem balanço crítico)."
        ),
    ]
    if pausa_cor:
        passo_a_passo_bambu.append(
            f"5. Clique em Slice plate, vá na aba Preview, arraste a barra lateral direita até a camada {pausa_cor['camada']}, clique com o botão direito no '+' e escolha Add Pause."
        )
    else:
        passo_a_passo_bambu.append(
            "5. Clique em Slice plate e confira a pré-visualização da primeira camada antes de imprimir."
        )

    return {
        "modelo": modelo,
        "impressora": impressora,
        "placa_recomendada": "Textured PEI Plate (padrão para PLA)",
        "orientacao": "Apoie a maior face plana na mesa (Z=0) para máxima aderência.",
        "perfil_fatiamento": {**perfil, "altura_camada_mm": round(camada_efetiva, 2)},
        "suporte": {
            "necessario": precisa_suporte,
            "texto": (
                f"Ativar suportes (há {balanco_mm2:g} mm² acima do ângulo limite)"
                if precisa_suporte
                else "Sem suportes necessários"
            ),
        },
        "medidas_mm": [round(float(v), 2) for v in medidas_mm],
        "pausa_cor": pausa_cor,
        "passo_a_passo_bambu": passo_a_passo_bambu,
        "checklist": [
            "Mesa limpa (sem poeira ou gordura das mãos)",
            "Filamento seco e carregado corretamente",
            "Pré-visualização de fatiamento conferida camada a camada no Bambu Studio",
        ],
    }
