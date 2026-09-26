"""Gera as quatro vistas padrão de um modelo OpenSCAD (isométrica, frente, direita e topo) com câmera fixa e parametrizada.

Serve para: comparar o modelo com uma referência sempre na mesma vista (portão de design da skill ideia-para-peca-3d), alimentar
a leitura visual da peça e mostrar o resultado ao usuário. Origem da ideia: Guia Mestre do usuário, seção 5 (render em 4 vistas).

Convenção das vistas (eixo z para cima, observador de "frente" em y < 0, como nos modelos "em pé" do projeto):
    iso      perspectiva, vista de cima em ângulo (rotação 55, 0, 25)
    frente   ortográfica, olhando ao longo de +y
    direita  ortográfica, olhando ao longo de -x
    topo     ortográfica, olhando de cima

Uso:
    python scripts/vistas.py modelos/arquivo.scad --saida stl/vistas [-D 'parte="montado"'] [-D 'alt="A"'] [--html]
Códigos de saída: 0 ok; 2 erro de uso ou de geração. Só biblioteca padrão.
"""

import argparse
import base64
import json
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import ciclo  # noqa: E402

VISTAS = {
    "iso": {"rotacao": (55, 0, 25), "projecao": "p"},
    "frente": {"rotacao": (90, 0, 0), "projecao": "o"},
    "direita": {"rotacao": (90, 0, 90), "projecao": "o"},
    "topo": {"rotacao": (0, 0, 0), "projecao": "o"},
}
FATOR_DISTANCIA = 2.4          # distância da câmera = maior dimensão x este fator (perspectiva); a ortográfica usa o mesmo valor


class ErroVistas(Exception):
    pass


def centro_e_tamanho(caixa):
    """De uma caixa {'min': [x, y, z], 'max': [x, y, z]} devolve (centro, maior_dimensao). Recusa caixa inválida ou vazia."""
    try:
        minimo, maximo = [float(v) for v in caixa["min"]], [float(v) for v in caixa["max"]]
    except (KeyError, TypeError, ValueError) as erro:
        raise ErroVistas(f"caixa envolvente inválida: {caixa!r}") from erro
    if len(minimo) != 3 or len(maximo) != 3:
        raise ErroVistas("a caixa envolvente deve ter 3 coordenadas")
    tamanho = [b - a for a, b in zip(minimo, maximo)]
    if any(t < 0 for t in tamanho) or max(tamanho) <= 0:
        raise ErroVistas("a caixa envolvente está vazia: o modelo não gerou geometria")
    centro = [(a + b) / 2 for a, b in zip(minimo, maximo)]
    return centro, max(tamanho)


def argumentos_da_vista(nome, centro, maior, tamanho_imagem=(1280, 960)):
    """Argumentos do OpenSCAD para uma vista: câmera, projeção e tamanho da imagem."""
    if nome not in VISTAS:
        raise ErroVistas(f"vista desconhecida: {nome!r} (use {', '.join(VISTAS)})")
    v = VISTAS[nome]
    rx, ry, rz = v["rotacao"]
    camera = ",".join(f"{x:.3f}" for x in (*centro, rx, ry, rz, maior * FATOR_DISTANCIA))
    return [f"--camera={camera}", f"--projection={v['projecao']}", f"--imgsize={tamanho_imagem[0]},{tamanho_imagem[1]}",
            "--colorscheme=Tomorrow"]


def caixa_do_modelo(cfg, scad, definicoes):
    """Roda o OpenSCAD para descobrir a caixa envolvente do modelo (exporta um STL descartável)."""
    with tempfile.TemporaryDirectory() as pasta:
        resumo, stl = Path(pasta) / "r.json", Path(pasta) / "t.stl"
        args = ["--backend=manifold", "--summary", "all", "--summary-file", str(resumo), "-o", str(stl)]
        for d in definicoes:
            args += ["-D", d]
        codigo, texto = ciclo.executar_openscad(cfg, [*args, str(scad)])
        if codigo != 0 or not resumo.exists():
            raise ErroVistas(f"o OpenSCAD não gerou o modelo (código {codigo}): {texto.strip()[-300:]}")
        return json.loads(resumo.read_text(encoding="utf-8"))["geometry"]["bounding_box"]


def gerar_vistas(cfg, scad, saida, definicoes=(), prefixo=None):
    scad = Path(scad)
    if not scad.is_file():
        raise ErroVistas(f"arquivo não encontrado: {scad}")
    caixa = caixa_do_modelo(cfg, scad, definicoes)
    centro, maior = centro_e_tamanho(caixa)
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    prefixo = prefixo or scad.stem
    arquivos = {}
    for nome in VISTAS:
        png = saida / f"{prefixo}_{nome}.png"
        args = ["--backend=manifold", *argumentos_da_vista(nome, centro, maior)]
        for d in definicoes:
            args += ["-D", d]
        codigo, texto = ciclo.executar_openscad(cfg, [*args, "-o", str(png), str(scad)])
        if codigo != 0 or not png.exists():
            raise ErroVistas(f"falha ao gerar a vista '{nome}' (código {codigo}): {texto.strip()[-300:]}")
        arquivos[nome] = png
    return arquivos


def pagina_html(titulo, arquivos):
    """Página HTML autocontida com as quatro vistas (imagens embutidas)."""
    def img(nome, png):
        dados = base64.b64encode(Path(png).read_bytes()).decode("ascii")
        return f'<figure><img alt="Vista {nome}" src="data:image/png;base64,{dados}"><figcaption>{nome}</figcaption></figure>'
    corpo = "".join(img(n, p) for n, p in arquivos.items())
    return (f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{titulo}</title>'
            "<style>body{font:16px system-ui;margin:16px}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:12px}"
            "img{max-width:100%}figcaption{text-align:center;font-weight:600}</style>"
            f"<h1>{titulo}</h1><main>{corpo}</main></html>")


def principal(argv=None):
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("scad")
    p.add_argument("--saida", default=str(RAIZ / "stl" / "vistas"))
    p.add_argument("-D", dest="definicoes", action="append", default=[], help='definição do OpenSCAD, ex.: -D \'alt="A"\'')
    p.add_argument("--prefixo")
    p.add_argument("--html", action="store_true", help="gera também uma página HTML com as quatro vistas")
    a = p.parse_args(argv)
    try:
        cfg = ciclo.carregar_json(RAIZ / "config" / "projeto.json")
        arquivos = gerar_vistas(cfg, a.scad, a.saida, a.definicoes, a.prefixo)
        for nome, png in arquivos.items():
            print(f"{nome}: {png}")
        if a.html:
            destino = Path(a.saida) / f"{a.prefixo or Path(a.scad).stem}_vistas.html"
            destino.write_text(pagina_html(a.prefixo or Path(a.scad).stem, arquivos), encoding="utf-8", newline="\n")
            print(f"html: {destino}")
    except (ErroVistas, OSError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(principal())
