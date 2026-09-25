"""Cria um modelo novo a partir do esqueleto: modelos/<nome>.scad, params/<nome>.json e params/<nome>.esperado.json.

Uso:
    python .claude/skills/openscad-parametrico/scripts/novo_modelo.py suporte_x --caixa 60 40 30

Não sobrescreve arquivo existente. Códigos de saída: 0 ok; 2 uso inválido. Só biblioteca padrão.
"""

import argparse
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
ESQUELETO = AQUI.parent / "esqueleto"
NOME_VALIDO = re.compile(r"^[a-z][a-z0-9_]{1,40}$")
LIMITE_MM = 180  # volume do A1 mini


class ErroUso(ValueError):
    """Argumento inválido ou arquivo já existente."""


def validar(nome, caixa):
    if not NOME_VALIDO.match(nome):
        raise ErroUso("nome deve ter 2 a 41 caracteres: minúsculas, dígitos e sublinhado, começando por letra")
    if len(caixa) != 3:
        raise ErroUso("a caixa precisa de três medidas: X Y Z")
    for v in caixa:
        if not (0 < v <= LIMITE_MM):
            raise ErroUso(f"medida {v} fora de 0 a {LIMITE_MM} mm (volume do A1 mini)")


def formatar(v):
    return str(int(v)) if float(v).is_integer() else str(v)


def preencher(texto, nome, caixa):
    x, y, z = (formatar(v) for v in caixa)
    return texto.replace("__NOME__", nome).replace("__X__", x).replace("__Y__", y).replace("__Z__", z)


def criar(nome, caixa, raiz=RAIZ, esqueleto=ESQUELETO):
    validar(nome, caixa)
    destinos = {
        "modelo.scad": raiz / "modelos" / f"{nome}.scad",
        "params.json": raiz / "params" / f"{nome}.json",
        "esperado.json": raiz / "params" / f"{nome}.esperado.json",
    }
    existentes = [str(d) for d in destinos.values() if d.exists()]
    if existentes:
        raise ErroUso("já existe, não sobrescrevo: " + ", ".join(existentes))
    for origem, destino in destinos.items():
        conteudo = preencher((esqueleto / origem).read_text(encoding="utf-8"), nome, caixa)
        destino.write_text(conteudo, encoding="utf-8", newline="\n")
    return list(destinos.values())


def principal(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("nome")
    p.add_argument("--caixa", nargs=3, type=float, required=True, metavar=("X", "Y", "Z"))
    args = p.parse_args(argv)
    try:
        criados = criar(args.nome, args.caixa)
    except ErroUso as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2
    for c in criados:
        print("criado:", c)
    return 0


if __name__ == "__main__":
    sys.exit(principal())
