"""Gerador do Cartão de Pré-voo para Bambu Lab A1 mini.

Módulo puro: calcula a camada exata de pausa para troca de cor e monta
as instruções objetivas de fatiamento para iniciantes no Bambu Studio.
"""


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


def gerar_cartao_preflight(modelo, medidas_mm, balanco_mm2, cfg, altura_troca_mm=None, altura_camada_mm=0.20):
    """Gera o dicionário estruturado do Cartão de Pré-voo da A1 mini."""
    impressora = cfg.get("impressora", {}).get("nome", "Bambu Lab A1 mini")
    area_tolerada = cfg.get("regras", {}).get("balanco_area_tolerada_mm2", 1.0)
    precisa_suporte = bool(balanco_mm2 is not None and balanco_mm2 > area_tolerada)

    pausa_cor = None
    if altura_troca_mm is not None and altura_troca_mm > 0:
        camada = calcular_camada_pausa(altura_troca_mm, altura_camada_mm)
        pausa_cor = {
            "altura_mm": round(float(altura_troca_mm), 2),
            "altura_camada_mm": round(float(altura_camada_mm), 2),
            "camada": camada,
            "instrucao": (
                f"Troca de cor em {altura_troca_mm:g} mm -> Inserir Pause na camada {camada} "
                f"do Bambu Studio (altura de camada {altura_camada_mm:.2f} mm)."
            ),
        }

    return {
        "modelo": modelo,
        "impressora": impressora,
        "placa_recomendada": "Textured PEI Plate (padrão para PLA)",
        "orientacao": "Apoie a maior face plana na mesa (Z=0) para máxima aderência.",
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
        "checklist": [
            "Mesa limpa (sem poeira ou gordura das mãos)",
            "Filamento seco e carregado corretamente",
            "Pré-visualização de fatiamento conferida camada a camada no Bambu Studio",
        ],
    }
