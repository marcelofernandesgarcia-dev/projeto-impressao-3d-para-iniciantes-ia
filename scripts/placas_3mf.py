"""Monta um projeto 3MF do Bambu Studio com as peças de um plano de placas por cor (params/*.placas.json).

Cada placa agrupa peças da mesma cor; as peças são lidas de stl/<modelo>_<parte>.stl (gerados por scripts/ciclo.py), centradas na
placa e apoiadas em z = 0. Verifica que as peças de uma placa cabem na cama. O 3MF contém os nomes reais quando os STL foram gerados
com o conjunto local: por isso *.3mf está no .gitignore.

LIMITAÇÃO (testada em 25/09/2026): o Bambu Studio abre este 3MF como "gerado por outro software" e carrega só a geometria; a
atribuição das peças às placas NÃO foi respeitada (as peças caíram todas na placa 1). O arquivo serve de ponto de partida, mas
as placas por cor ainda precisam ser montadas na interface do Bambu Studio.

RECOMENDADO: --stl-por-placa DIR grava um STL por placa; no Bambu Studio, um projeto por placa (Ctrl+N, Ctrl+I, Ctrl+S).

Uso: python scripts/placas_3mf.py params/letreiro_familia_v2.placas.json --stl-por-placa stl/placas
Só biblioteca padrão.
"""

import argparse
import json
import struct
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

RAIZ = Path(__file__).resolve().parent.parent
FOLGA_ENTRE_PECAS = 5.0        # mm entre peças na mesma placa
ESPACO_ENTRE_PLACAS = 0.2      # fração da cama que o Bambu Studio deixa entre placas (grade de placas)
COLUNAS = 3


class ErroPlacas(Exception):
    pass


def ler_stl_binario(caminho):
    """Devolve (vertices, triangulos) com vértices deduplicados. Recusa arquivo ausente, truncado ou ASCII."""
    caminho = Path(caminho)
    if not caminho.is_file():
        raise ErroPlacas(f"STL não encontrado: {caminho}; rode scripts/ciclo.py do modelo antes")
    dados = caminho.read_bytes()
    if len(dados) < 84:
        raise ErroPlacas(f"STL truncado: {caminho}")
    n = struct.unpack_from("<I", dados, 80)[0]
    if len(dados) != 84 + 50 * n:
        raise ErroPlacas(f"STL não é binário ou está truncado: {caminho}")
    indice, vertices, triangulos = {}, [], []
    for i in range(n):
        base = 84 + 50 * i + 12
        tri = []
        for k in range(3):
            v = tuple(round(x, 5) for x in struct.unpack_from("<3f", dados, base + 12 * k))
            if v not in indice:
                indice[v] = len(vertices)
                vertices.append(v)
            tri.append(indice[v])
        if len(set(tri)) == 3:
            triangulos.append(tuple(tri))
    if not triangulos:
        raise ErroPlacas(f"STL sem triângulos: {caminho}")
    return vertices, triangulos


def caixa(vertices):
    return [(min(v[i] for v in vertices), max(v[i] for v in vertices)) for i in range(3)]


def posicionar(pecas, cama):
    """Empilha as peças de uma placa em y, centradas em x; devolve o deslocamento (dx, dy) do canto mínimo de cada peça
    em relação ao canto da placa. Levanta ErroPlacas se não couber."""
    larguras = [p["caixa"][0][1] - p["caixa"][0][0] for p in pecas]
    alturas = [p["caixa"][1][1] - p["caixa"][1][0] for p in pecas]
    total_y = sum(alturas) + FOLGA_ENTRE_PECAS * (len(pecas) - 1)
    if max(larguras) > cama or total_y > cama:
        raise ErroPlacas(f"peças não cabem na cama de {cama} mm: largura máx. {max(larguras):.1f}, altura somada {total_y:.1f}")
    y, saida = (cama - total_y) / 2, []
    for larg, alt in zip(larguras, alturas):
        saida.append(((cama - larg) / 2, y))
        y += alt + FOLGA_ENTRE_PECAS
    return saida


def origem_da_placa(indice, cama):
    passo = cama * (1 + ESPACO_ENTRE_PLACAS)
    return (indice % COLUNAS) * passo, -(indice // COLUNAS) * passo


def montar(plano, pasta_stl, com_origem_da_placa=True):
    cama = plano["cama_mm"]
    objetos, placas = [], []
    for i, placa in enumerate(plano["placas"]):
        pecas = []
        for item in placa["pecas"]:
            v, t = ler_stl_binario(Path(pasta_stl) / f"{item['modelo']}_{item['parte']}.stl")
            pecas.append({"nome": f"{item['modelo']}_{item['parte']}", "v": v, "t": t, "caixa": caixa(v)})
        deslocamentos = posicionar(pecas, cama)
        ox, oy = origem_da_placa(i, cama) if com_origem_da_placa else (0.0, 0.0)
        ids = []
        for p, (dx, dy) in zip(pecas, deslocamentos):
            (x0, _), (y0, _), (z0, _) = p["caixa"]
            p["v"] = [(x - x0 + dx + ox, y - y0 + dy + oy, z - z0) for x, y, z in p["v"]]
            objetos.append(p)
            ids.append(len(objetos))
        placas.append({"nome": placa["nome"], "ids": ids})
    return objetos, placas


def escrever_stl_binario(vertices, triangulos, caminho):
    dados = bytearray(b"placa por cor".ljust(80, b"\x00")) + struct.pack("<I", len(triangulos))
    for a, b, c in triangulos:
        dados += struct.pack("<3f", 0, 0, 0)
        for i in (a, b, c):
            dados += struct.pack("<3f", *vertices[i])
        dados += b"\x00\x00"
    Path(caminho).write_bytes(bytes(dados))


def escrever_stls_por_placa(objetos, placas, pasta):
    """Um STL por placa, com as peças da placa já separadas e centradas na cama. Serve para importar uma placa por vez no Bambu
    Studio sem a pergunta 'objeto com várias partes' nem a sobreposição das peças (o Bambu centra cada arquivo importado)."""
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    saidas = []
    for placa in placas:
        vertices, triangulos = [], []
        for n in placa["ids"]:
            o = objetos[n - 1]
            base = len(vertices)
            vertices += o["v"]
            triangulos += [(a + base, b + base, c + base) for a, b, c in o["t"]]
        arquivo = pasta / f"{placa['nome']}.stl"
        escrever_stl_binario(vertices, triangulos, arquivo)
        saidas.append(arquivo)
    return saidas


def escrever_3mf(objetos, placas, saida):
    ns = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
          'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"')
    recursos = []
    for n, o in enumerate(objetos, 1):
        vs = "".join(f'<vertex x="{x:.5f}" y="{y:.5f}" z="{z:.5f}"/>' for x, y, z in o["v"])
        ts = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in o["t"])
        recursos.append(f'<object id="{n}" type="model"><mesh><vertices>{vs}</vertices><triangles>{ts}</triangles></mesh></object>')
    itens = "".join(f'<item objectid="{n}" printable="1"/>' for n in range(1, len(objetos) + 1))
    modelo = (f'<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" {ns}>'
              '<metadata name="Application">BambuStudio-02.00.00</metadata><metadata name="BambuStudio:3mfVersion">1</metadata>'
              f'<resources>{"".join(recursos)}</resources><build>{itens}</build></model>')
    linhas = ['<?xml version="1.0" encoding="UTF-8"?><config>']
    for n, o in enumerate(objetos, 1):
        linhas.append(f'<object id="{n}"><metadata key="name" value={quoteattr(o["nome"])}/><metadata key="extruder" value="1"/></object>')
    for i, p in enumerate(placas, 1):
        linhas.append(f'<plate><metadata key="plater_id" value="{i}"/><metadata key="plater_name" value={quoteattr(p["nome"])}/>'
                      '<metadata key="locked" value="false"/>')
        for n in p["ids"]:
            linhas.append(f'<model_instance><metadata key="object_id" value="{n}"/><metadata key="instance_id" value="0"/></model_instance>')
        linhas.append("</plate>")
    linhas.append("</config>")
    tipos = ('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
             '<Default Extension="config" ContentType="text/xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    saida = Path(saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", tipos)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", modelo)
        z.writestr("Metadata/model_settings.config", "".join(linhas))
    return saida


def principal(argv=None):
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("plano")
    p.add_argument("--saida", help="arquivo 3MF com todas as placas (o Bambu Studio o abre só com a geometria)")
    p.add_argument("--stl-por-placa", help="pasta para gravar um STL por placa (recomendado)")
    p.add_argument("--stl", default=str(RAIZ / "stl"))
    a = p.parse_args(argv)
    try:
        plano = json.loads(Path(a.plano).read_text(encoding="utf-8"))
        if not a.saida and not a.stl_por_placa:
            raise ErroPlacas("informe --saida e/ou --stl-por-placa")
        if a.stl_por_placa:
            objetos, placas = montar(plano, a.stl, com_origem_da_placa=False)
            for arquivo in escrever_stls_por_placa(objetos, placas, a.stl_por_placa):
                print(arquivo)
        if a.saida:
            objetos, placas = montar(plano, a.stl)
            escrever_3mf(objetos, placas, a.saida)
    except (OSError, json.JSONDecodeError, KeyError, ErroPlacas) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    print(f"{len(objetos)} peças em {len(placas)} placas")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
