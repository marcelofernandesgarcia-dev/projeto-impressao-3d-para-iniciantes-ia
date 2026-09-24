"""Analisa um STL externo (de IA, de terceiros ou de outro programa) antes de fatiar.

Uso:
    python scripts/analisar_stl.py modelo.stl
    python scripts/analisar_stl.py modelo.stl --medida z=122 --saida modelo_122.stl

Verifica: malha fechada, peças separadas, medidas, volume, faces suspensas além do balanço máximo,
unidade suspeita e se cabe no volume da impressora. Com --medida, reescala de forma uniforme para que
o eixo indicado tenha a medida real (paquímetro) e, com --saida, grava o STL escalado e assentado na
mesa. Aceita STL binário e ASCII. Somente biblioteca padrão do Python.

Códigos de saída: 0 sem erros (pode haver avisos); 1 erros na análise; 2 uso ou configuração inválidos.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import malha  # noqa: E402
import regras  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
OK, REPROVADO, ERRO_USO = 0, 1, 2


def carregar_config(caminho):
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            cfg = json.load(arquivo)
    except FileNotFoundError as erro:
        raise regras.ErroConfiguracao(f"configuração não encontrada: {caminho}") from erro
    except json.JSONDecodeError as erro:
        raise regras.ErroConfiguracao(f"JSON inválido em {caminho}: {erro}") from erro
    regras.validar_configuracao(cfg)
    try:
        cfg["analise"]["tamanho_minimo_plausivel_mm"]
        cfg["analise"]["tamanho_maximo_plausivel_mm"]
    except (KeyError, TypeError) as erro:
        raise regras.ErroConfiguracao(f"configuração sem a seção 'analise': falta {erro}") from erro
    return cfg


def interpretar_medida(texto):
    """'z=122' -> ('z', 122.0)."""
    try:
        eixo, valor = texto.split("=", 1)
        return eixo.strip().lower(), float(valor.replace(",", "."))
    except ValueError as erro:
        raise regras.ErroConfiguracao(f"use --medida EIXO=MM, por exemplo z=122 (recebido {texto!r})") from erro


def analisar(triangulos, cfg):
    dims = malha.dimensoes(triangulos)
    topologia = malha.analisar_topologia(triangulos)
    r = cfg["regras"]
    balanco = malha.area_em_balanco(triangulos, r["angulo_balanco_max_graus"])
    aviso_unidade = malha.unidade_suspeita(
        dims, cfg["analise"]["tamanho_minimo_plausivel_mm"], cfg["analise"]["tamanho_maximo_plausivel_mm"])
    veredito = regras.avaliar_analise(
        topologia, dims, cfg["impressora"]["volume_mm"], balanco, r["balanco_area_tolerada_mm2"],
        r["angulo_balanco_max_graus"], aviso_unidade)
    return {
        "dimensoes_mm": [round(d, 3) for d in dims],
        "volume_mm3": round(malha.volume_de_triangulos(triangulos), 3),
        "triangulos": topologia["triangulos_validos"],
        "arestas_abertas": topologia["arestas_abertas"],
        "arestas_nao_manifold": topologia["arestas_nao_manifold"],
        "componentes": topologia["componentes"],
        "balanco_mm2": round(balanco, 3),
        **veredito,
    }


def imprimir_relatorio(nome, relatorio, fator=None):
    x, y, z = relatorio["dimensoes_mm"]
    print(f"Arquivo: {nome}")
    if fator is not None:
        print(f"Escala aplicada: x{fator:.6g}")
    print(f"Medidas: {x:g} x {y:g} x {z:g} mm   Volume: {relatorio['volume_mm3']:g} mm3   Triângulos: {relatorio['triangulos']}")
    print(f"Malha: {relatorio['arestas_abertas']} arestas abertas, {relatorio['arestas_nao_manifold']} não-manifold, "
          f"{relatorio['componentes']} peça(s)")
    print(f"Faces suspensas além do balanço: {relatorio['balanco_mm2']:g} mm2")
    for erro in relatorio["erros"]:
        print(f"ERRO: {erro}")
    for aviso in relatorio["avisos"]:
        print(f"AVISO: {aviso}")
    print("RESULTADO: " + ("aprovado" if relatorio["ok"] else "reprovado"))


def principal(argv=None):
    p = argparse.ArgumentParser(description="Analisa um STL externo antes de fatiar")
    p.add_argument("arquivo")
    p.add_argument("--medida", help="reescala uniformemente para que EIXO tenha MM (ex.: z=122)")
    p.add_argument("--saida", help="grava o STL escalado e assentado na mesa (exige --medida)")
    p.add_argument("--json", action="store_true", help="imprime o relatório em JSON")
    p.add_argument("--config", default=str(RAIZ / "config" / "projeto.json"))
    args = p.parse_args(argv)
    try:
        cfg = carregar_config(args.config)
        if args.saida and not args.medida:
            raise regras.ErroConfiguracao("--saida exige --medida (o arquivo gravado é o escalado)")
        triangulos = malha.ler_stl(args.arquivo)
        fator = None
        if args.medida:
            eixo, valor = interpretar_medida(args.medida)
            fator = malha.fator_de_escala(malha.dimensoes(triangulos), eixo, valor)
            triangulos = malha.escalar(triangulos, fator)
        relatorio = analisar(triangulos, cfg)
        if args.saida:
            malha.gravar_stl_binario(malha.assentar_na_mesa(triangulos), args.saida)
            relatorio["saida"] = str(args.saida)
    except (regras.ErroConfiguracao, malha.ErroMalha) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return ERRO_USO
    if args.json:
        print(json.dumps({**relatorio, "fator_de_escala": fator}, ensure_ascii=False, indent=2))
    else:
        imprimir_relatorio(args.arquivo, relatorio, fator)
    return OK if relatorio["ok"] else REPROVADO


if __name__ == "__main__":
    sys.exit(principal())
