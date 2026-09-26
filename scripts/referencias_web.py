"""Base de referências visuais da web (MakerWorld e Pinterest) para o projeto 3D: baixa, valida e registra imagens por tema.

Uso:
    python scripts/referencias_web.py --tema 1 --itens itens_tema_01.json
    python scripts/referencias_web.py --indice          (regera o índice geral e as notas de todos os temas)

O JSON de itens é uma lista de objetos com: fonte ("makerworld" ou "pinterest"), cor ("uma-cor" ou "multicolor"), id, titulo,
autor (opcional), img (caminho da imagem na fonte) e busca (termo pesquisado).

Regras (usuário, 26/09/2026): uso só para consulta das imagens; sem redistribuição; imagens de terceiros ficam FORA do Git
(o espelho do cofre ignora imagens dentro de `Referências`). A classificação "uma cor" x "multicolor" vem do termo de busca e
NÃO foi conferida modelo a modelo: é hipótese a confirmar.
Somente biblioteca padrão + Pillow.
"""

import argparse
import hashlib
import io
import json
import logging
import re
import shutil
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import date
from pathlib import Path

from PIL import Image, UnidentifiedImageError

log = logging.getLogger("referencias_web")

DESTINO_PADRAO = Path(r"C:\Users\marce\OneDrive\Imagens\IMAGENS REFERENCIAS 3D")
COFRE_PADRAO = Path(r"C:\Users\marce\Cerebro Pessoal")
PASTA_WEB_NO_COFRE = Path("Impressão 3D") / "Referências" / "Web"
LADO_MAXIMO = 800
QUALIDADE_JPEG = 88
TAMANHO_MINIMO_PX = 200
PAUSA_ENTRE_DOWNLOADS_S = 0.4
AGENTE = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) referencia-pessoal"

TEMAS = {
    1: ("01_Acessorios_de_Organizacao", "Acessórios de Organização", "suportes para cabos, organizadores de gaveta, porta-canetas, ganchos de parede"),
    2: ("02_Suportes_e_Docks", "Suportes e Docks", "suportes para celular, notebooks, fones de ouvido, controles de videogame"),
    3: ("03_Utensilios_Domesticos_e_Decoracao", "Utensílios Domésticos e Decoração", "vasos de plantas, porta-copos, abajures, luminárias, puxadores"),
    4: ("04_Ferramentas_e_Gabaritos", "Ferramentas e Gabaritos", "gabaritos para marcenaria, organizadores de broca, chaves personalizadas, caixas de ferramentas"),
    5: ("05_Fotografia_e_Video", "Acessórios para Fotografia e Vídeo", "suportes para câmeras, adaptadores para tripé, parassóis de lente, mounts de ação"),
    6: ("06_Pecas_de_Reposicao_e_Manutencao", "Peças de Reposição e Manutenção", "engrenagens, tampas, roldanas, pés niveladores, presilhas"),
    7: ("07_Colecionaveis_e_Action_Figures", "Colecionáveis e Action Figures", "estátuas de personagens, bustos, réplicas de itens de filmes e jogos"),
    8: ("08_Jogos_de_Tabuleiro_e_RPG", "Jogos de Tabuleiro e RPG", "miniaturas, torres de dados, organizadores de cartas, terrenos modulares"),
    9: ("09_Brinquedos_e_Jogos_Educativos", "Brinquedos e Jogos Educativos", "quebra-cabeças 3D, blocos de montar, engrenagens interativas, modelos anatômicos"),
    10: ("10_Modding_de_PC", "Acessórios de Modding para PC", "suportes para placa de vídeo, grelhas para ventoinhas, organizadores de cabos PSU"),
    11: ("11_Robotica_e_Eletronica", "Componentes para Robótica e Eletrônica", "cases para Raspberry Pi e Arduino, chassis de robôs, suportes para sensores"),
    12: ("12_Veiculos_e_Automoveis", "Acessórios para Veículos e Automóveis", "organizadores de console, suportes de painel, presilhas para acabamento"),
    13: ("13_Motos_e_Motocicletas", "Motos e Motocicletas", "suportes ergonômicos para GPS/celular, protetores de chave/painel, espaçadores, organizadores de oficina"),
    14: ("14_Jardinagem_e_Horta", "Jardinagem e Horta", "etiquetas para plantas, vasos autoirrigáveis, conectores para tubos de irrigação, suportes para mangueira"),
    15: ("15_Relaxamento_e_Bem-Estar", "Relaxamento e Bem-Estar", "massageadores manuais, queimadores de incenso, difusores de aroma, organizadores de óleos essenciais"),
    16: ("16_Moda_e_Wearables", "Moda e Wearables", "óculos de sol conceituais, bijuterias, fivelas, adereços de cosplay"),
    17: ("17_Artigos_para_Pets", "Artigos para Pets", "brinquedos interativos, comedouros lentos, identificadores para coleiras, suportes para potes"),
    18: ("18_Prototipagem_Industrial_e_Arquitetura", "Prototipagem Industrial e Arquitetura", "maquetes físicas, protótipos funcionais de produtos, modelos de estudo"),
    19: ("19_Instrumentos_e_Acessorios_Musicais", "Instrumentos e Acessórios Musicais", "palhetas, suportes para instrumentos, surdinhas, corpos de instrumentos modulares"),
    20: ("20_Assistencia_e_Ergonomia", "Dispositivos de Assistência e Ergonomia", "adaptadores de pegada, suportes para elevação, abridores de potes"),
    21: ("21_Modelismo_e_Espaco_RC", "Modelismo e Espaço (RC)", "aeromodelos, chassis de carros de controle remoto, peças para drones FPV"),
    22: ("22_Litofanias_e_Arte_Visual", "Litofanias e Arte Visual", "painéis fotográficos translúcidos impressos em relevo para iluminação traseira"),
}
FONTES = {"makerworld": "MakerWorld", "pinterest": "Pinterest"}
CORES = {"uma-cor": "uma cor", "multicolor": "mais de uma cor"}


class ErroReferenciaWeb(Exception):
    """Item inválido ou download que não gerou uma imagem utilizável."""


def url_pagina(item):
    if item["fonte"] == "makerworld":
        return f"https://makerworld.com/en/models/{item['id']}"
    return f"https://br.pinterest.com/pin/{item['id']}/"


def url_imagem(item):
    img = item["img"]
    if item["fonte"] == "makerworld":
        return f"https://makerworld.bblmw.com/makerworld/{img}?x-oss-process=image/resize,w_{LADO_MAXIMO}"
    return "https://i.pinimg.com/" + re.sub(r"^\d+x/", "736x/", img)


def slug_seguro(texto, limite=40):
    s = re.sub(r"[^A-Za-z0-9]+", "-", texto).strip("-").lower()
    return s[:limite] or "sem-id"


def nome_arquivo(numero_no_tema, item):
    return f"{numero_no_tema:02d}_{item['cor']}_{item['fonte']}_{slug_seguro(item['id'])}.jpg"


def validar_item(item):
    faltando = [c for c in ("fonte", "cor", "id", "titulo", "img", "busca") if not str(item.get(c, "")).strip()]
    if faltando:
        raise ErroReferenciaWeb(f"item sem campos obrigatórios {faltando}: {item.get('id', '?')}")
    if item["fonte"] not in FONTES:
        raise ErroReferenciaWeb(f"fonte desconhecida: {item['fonte']!r}")
    if item["cor"] not in CORES:
        raise ErroReferenciaWeb(f"cor desconhecida: {item['cor']!r} (use uma-cor ou multicolor)")


def sha256_bytes(dados):
    return hashlib.sha256(dados).hexdigest()


def preparar_jpeg(dados):
    """Bytes baixados -> (bytes JPEG, largura, altura). Recusa o que não é imagem legível ou é pequeno demais."""
    try:
        im = Image.open(io.BytesIO(dados))
        im.load()
    except (UnidentifiedImageError, OSError) as erro:
        raise ErroReferenciaWeb(f"o download não é uma imagem legível: {erro}") from erro
    if min(im.size) < TAMANHO_MINIMO_PX:
        raise ErroReferenciaWeb(f"imagem pequena demais: {im.size}")
    im = im.convert("RGB")
    im.thumbnail((LADO_MAXIMO, LADO_MAXIMO))
    saida = io.BytesIO()
    im.save(saida, "JPEG", quality=QUALIDADE_JPEG)
    return saida.getvalue(), im.size[0], im.size[1]


def baixar(url, tentativas=3):
    requisicao = urllib.request.Request(url, headers={"User-Agent": AGENTE, "Referer": url.split("/")[0] + "//" + url.split("/")[2] + "/"})
    ultimo = None
    for n in range(1, tentativas + 1):
        try:
            with urllib.request.urlopen(requisicao, timeout=30) as resposta:
                return resposta.read()
        except (urllib.error.URLError, TimeoutError, ConnectionError) as erro:
            ultimo = erro
            log.warning("falha no download (tentativa %d de %d)", n, tentativas, extra={"contexto": {"url": url, "erro": str(erro)}})
            time.sleep(1.5 * n)
    raise ErroReferenciaWeb(f"download falhou depois de {tentativas} tentativas: {ultimo}")


def carregar_indice(pasta_tema):
    caminho = pasta_tema / "_indice.json"
    return json.loads(caminho.read_text(encoding="utf-8")) if caminho.is_file() else []


def gravar_indice(pasta_tema, registros):
    (pasta_tema / "_indice.json").write_text(json.dumps(registros, ensure_ascii=False, indent=2), encoding="utf-8")


def celula(texto):
    """Texto seguro para célula de tabela (sem barra vertical, crase nem quebra de linha)."""
    return re.sub(r"[|`\r\n]+", " ", str(texto)).strip()


def montar_nota(numero, registros, hoje=None):
    """Nota do tema no formato lido por scripts/referencias.py::verificar_integridade (linhas `| `arquivo` | ... | `sha256` |`)."""
    pasta, titulo, exemplos = TEMAS[numero]
    hoje = hoje or date.today().isoformat()
    n_uma = sum(1 for r in registros if r["cor"] == "uma-cor")
    n_multi = sum(1 for r in registros if r["cor"] == "multicolor")
    linhas = [
        "---", "tipo: referencia", "status: arquivada", f"data: {hoje}", f"recebida: {hoje}",
        f"resumo: Referências visuais da web para o tema {titulo}: {n_uma} de uma cor e {n_multi} de mais de uma cor; só consulta.",
        "fonte: MakerWorld e Pinterest, consultados pelo navegador com autorização do usuário em 26/09/2026",
        "origem: terceiros", "direitos: de terceiros; só referência, uso pessoal, sem redistribuição", "privacidade: não versionar no Git",
        "tags: [impressao-3d, referencia, web]", "---",
        f"# Referências web - {titulo}",
        "Índice: [[Referências web - índice]] · [[Impressão 3D com IA - MOC]]", "",
        f"Tema: **{titulo}** ({exemplos}). Imagens de terceiros, arquivadas só para estudo; os autores e os links estão na tabela de origem. "
        "**A classificação \"uma cor\" ou \"mais de uma cor\" vem do termo de busca e não foi conferida modelo a modelo (hipótese).**", "",
        "## Arquivos e integridade", "| Arquivo | Descrição | SHA-256 |", "|---|---|---|",
    ]
    for r in registros:
        linhas.append(f"| `{pasta}/{r['arquivo']}` | {celula(r['titulo'])[:90]} | `{r['sha256']}` |")   # caminho relativo à nota, como a verificação espera
    linhas += ["", "## Origem", "| Arquivo | Fonte | Cor (pela busca) | Autor | Busca | Link |", "|---|---|---|---|---|---|"]
    for r in registros:
        linhas.append(f"| {r['arquivo']} | {FONTES[r['fonte']]} | {CORES[r['cor']]} | {celula(r.get('autor', '')) or '-'} | {celula(r['busca'])} | {r['url']} |")
    linhas += ["", "## Galeria"]
    for r in registros:
        linhas += [f"**{celula(r['titulo'])[:90]}** ({CORES[r['cor']]}, {FONTES[r['fonte']]})", f"![[{r['arquivo']}]]", ""]
    return "\n".join(linhas) + "\n"


def montar_indice_geral(por_tema, hoje=None):
    hoje = hoje or date.today().isoformat()
    linhas = ["---", "tipo: estudo", "status: ativo", f"data: {hoje}",
              "resumo: Índice das referências visuais da web por tema (MakerWorld e Pinterest), com contagem de imagens de uma cor e de mais de uma cor.",
              "fonte: notas de cada tema", "tags: [impressao-3d, referencia, web]", "---",
              "# Referências web - índice", "Voltar ao [[Impressão 3D com IA - MOC]] · Estudo de técnicas: [[Mapa de técnicas de cor e relevo]] · Ficha: [[Ficha de estudo de referência]]", "",
              "Regras: uso só para consulta; imagens de terceiros ficam fora do Git; a cor é classificada pelo termo de busca (hipótese).", "",
              "| Tema | Uma cor | Mais de uma cor | Total |", "|---|---|---|---|"]
    for numero in sorted(TEMAS):
        regs = por_tema.get(numero, [])
        _, titulo, _ = TEMAS[numero]
        u = sum(1 for r in regs if r["cor"] == "uma-cor")
        m = sum(1 for r in regs if r["cor"] == "multicolor")
        alvo = f"[[Referências web - {titulo}]]" if regs else titulo
        linhas.append(f"| {alvo} | {u} | {m} | {len(regs)} |")
    return "\n".join(linhas) + "\n"


def processar_tema(numero, itens, destino, cofre):
    pasta, titulo, _ = TEMAS[numero]
    pasta_destino = destino / pasta
    pasta_cofre = cofre / PASTA_WEB_NO_COFRE / pasta
    pasta_destino.mkdir(parents=True, exist_ok=True)
    pasta_cofre.mkdir(parents=True, exist_ok=True)
    registros = carregar_indice(pasta_destino)
    ja = {(r["fonte"], r["id"]) for r in registros}
    falhas = []
    for item in itens:
        try:
            validar_item(item)
            if (item["fonte"], item["id"]) in ja:
                log.info("item já registrado, ignorado", extra={"contexto": {"id": item["id"]}})
                continue
            jpeg, largura, altura = preparar_jpeg(baixar(url_imagem(item)))
            arquivo = nome_arquivo(len(registros) + 1, item)
            (pasta_destino / arquivo).write_bytes(jpeg)
            shutil.copyfile(pasta_destino / arquivo, pasta_cofre / arquivo)
            registros.append({"arquivo": arquivo, "fonte": item["fonte"], "cor": item["cor"], "id": item["id"], "titulo": item["titulo"],
                              "autor": item.get("autor", ""), "busca": item["busca"], "url": url_pagina(item), "largura": largura,
                              "altura": altura, "bytes": len(jpeg), "sha256": sha256_bytes(jpeg), "baixado_em": date.today().isoformat()})
            ja.add((item["fonte"], item["id"]))
            time.sleep(PAUSA_ENTRE_DOWNLOADS_S)
        except ErroReferenciaWeb as erro:
            log.error("item não registrado", extra={"contexto": {"id": item.get("id"), "erro": str(erro)}})
            falhas.append((item.get("id"), str(erro)))
    gravar_indice(pasta_destino, registros)
    (pasta_cofre.parent / f"Referências web - {titulo}.md").write_text(montar_nota(numero, registros), encoding="utf-8")
    return registros, falhas


def regerar_indice(destino, cofre):
    por_tema = {}
    for numero, (pasta, titulo, _) in TEMAS.items():
        regs = carregar_indice(destino / pasta)
        por_tema[numero] = regs
        if regs:
            pasta_cofre = cofre / PASTA_WEB_NO_COFRE
            (pasta_cofre / f"Referências web - {titulo}.md").write_text(montar_nota(numero, regs), encoding="utf-8")
    (cofre / PASTA_WEB_NO_COFRE / "Referências web - índice.md").write_text(montar_indice_geral(por_tema), encoding="utf-8")
    return por_tema


class FormatoJson(logging.Formatter):
    def __init__(self, correlacao):
        super().__init__()
        self.correlacao = correlacao

    def format(self, registro):
        linha = {"nivel": registro.levelname, "mensagem": registro.getMessage(), "correlacao": self.correlacao}
        linha.update(getattr(registro, "contexto", {}))
        return json.dumps(linha, ensure_ascii=False)


def principal(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--tema", type=int, choices=sorted(TEMAS))
    p.add_argument("--itens", type=Path)
    p.add_argument("--indice", action="store_true", help="regera as notas e o índice geral a partir dos arquivos _indice.json")
    p.add_argument("--destino", type=Path, default=DESTINO_PADRAO)
    p.add_argument("--cofre", type=Path, default=COFRE_PADRAO)
    args = p.parse_args(argv)
    manipulador = logging.StreamHandler(sys.stderr)
    manipulador.setFormatter(FormatoJson(uuid.uuid4().hex[:8]))
    log.addHandler(manipulador)
    log.setLevel(logging.INFO)
    if args.indice:
        por_tema = regerar_indice(args.destino, args.cofre)
        print(f"Índice regerado: {sum(len(v) for v in por_tema.values())} imagens em {sum(1 for v in por_tema.values() if v)} temas.")
        return 0
    if args.tema is None or args.itens is None:
        p.error("informe --tema e --itens, ou use --indice")
    try:
        itens = json.loads(args.itens.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as erro:
        log.error("arquivo de itens ilegível", extra={"contexto": {"arquivo": str(args.itens), "erro": str(erro)}})
        print(f"Não foi possível ler {args.itens}: {erro}", file=sys.stderr)
        return 2
    registros, falhas = processar_tema(args.tema, itens, args.destino, args.cofre)
    print(f"Tema {args.tema} ({TEMAS[args.tema][1]}): {len(registros)} imagens registradas; {len(falhas)} falhas.")
    for id_, motivo in falhas:
        print(f"  falha em {id_}: {motivo}", file=sys.stderr)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(principal())
