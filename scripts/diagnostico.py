"""Módulo de calibração visual de folgas e diagnóstico de falhas físicas.

Conecta o assistente web à tabela folgas_encaixe_mm de config/projeto.json
(validada por regras.validar_folgas_encaixe) e aos erros curados em ebook/erros.json.
"""

import json
from pathlib import Path

import regras

SINTOMAS_FISICOS = [
    {
        "id": "stringing",
        "titulo": "Fios finos entre as partes (Stringing)",
        "aparencia": "Teias ou fios finos de plástico ligando uma torre ou letra à outra.",
        "causa": "Temperatura um pouco alta para o filamento ou retração insuficiente no movimento livre.",
        "ajuste_bambu": "Em Filament settings, reduza a temperatura do bico em 5 °C e ative/aumente Retraction (0.8 mm na A1 mini).",
        "icone": "fios",
    },
    {
        "id": "warping",
        "titulo": "Pontas levantaram da mesa (Warping)",
        "aparencia": "Os cantos da base descolam da placa durante a impressão e ficam curvos para cima.",
        "causa": "Gordura/poeira na mesa Textured PEI, corrente de ar ou peça com cantos retos grandes.",
        "ajuste_bambu": "Lave a placa com detergente neutro e água, evite tocar com os dedos e ative Brim (Outer brim only, 5 mm) em Others.",
        "icone": "warping",
    },
    {
        "id": "encaixe",
        "titulo": "Encaixe não entra ou ficou frouxo",
        "aparencia": "Pino ou tampa trava antes de fechar, ou entra solto demais sem firmeza.",
        "causa": "A folga padrão do modelo não bate com a expansão real do seu filamento na impressora.",
        "ajuste_bambu": "Imprima a Placa de Calibração de Folga e atualize seus valores na aba Calibração de Folgas ao lado.",
        "icone": "encaixe",
    },
    {
        "id": "topo_buracos",
        "titulo": "Camada de cima com buracos ou falhas",
        "aparencia": "A superfície superior deixa ver a grade interna ou tem pequenos vãos entre linhas.",
        "causa": "Poucas camadas superiores (Top shell layers) ou preenchimento baixo demais para sustentar o teto.",
        "ajuste_bambu": "Em Strength, aumente Top shell layers para 4 ou 5 e use pelo menos 15% de preenchimento (Gyroid).",
        "icone": "buracos",
    },
]


def carregar_erros_ebook(caminho_erros):
    """Lê os erros curados em ebook/erros.json, retornando lista vazia se ausente."""
    p = Path(caminho_erros)
    if not p.exists():
        return []
    return json.loads(p.read_text(encoding="utf-8"))


def atualizar_folgas_projeto(caminho_config, novas_folgas):
    """Valida e grava folgas_encaixe_mm em config/projeto.json sem corromper o arquivo."""
    p = Path(caminho_config)
    cfg = json.loads(p.read_text(encoding="utf-8"))
    convertidas = {k: round(float(v), 3) for k, v in novas_folgas.items()}
    regras.validar_folgas_encaixe(convertidas)
    cfg["regras"]["folgas_encaixe_mm"] = convertidas
    # Mantém folga_furo_mm e folga_encaixe_mm alinhadas ao tipo 'close', conforme projeto.json
    cfg["regras"]["folga_furo_mm"] = convertidas["close"]
    cfg["regras"]["folga_encaixe_mm"] = convertidas["close"]
    regras.validar_configuracao(cfg)
    p.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return convertidas
