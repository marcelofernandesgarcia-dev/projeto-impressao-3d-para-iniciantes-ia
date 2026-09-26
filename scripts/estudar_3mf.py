"""Estuda um arquivo 3MF do Bambu Studio (somente leitura): licença, autor, peças, placas, filamentos, código G por camada e configurações.

Uso:
    python scripts/estudar_3mf.py arquivo.3mf                 (resumo em texto)
    python scripts/estudar_3mf.py arquivo.3mf --json saida.json   (grava também tudo em JSON)

Nunca altera o arquivo. Só biblioteca padrão. Texto de descrição do autor é reduzido a texto simples (sem HTML) e cortado.
"""

import argparse
import html
import json
import logging
import re
import sys
import uuid
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

log = logging.getLogger("estudar_3mf")

# Configurações que mais explicam COMO a peça foi preparada (nomes do project_settings.config do Bambu Studio).
CHAVES_PRINCIPAIS = [
    "printer_settings_id", "print_settings_id", "filament_settings_id", "printer_model", "nozzle_diameter",
    "layer_height", "initial_layer_print_height", "wall_loops", "top_shell_layers", "bottom_shell_layers",
    "top_shell_thickness", "bottom_shell_thickness", "sparse_infill_density", "sparse_infill_pattern",
    "enable_support", "support_type", "support_style", "support_threshold_angle", "support_on_build_plate_only",
    "brim_type", "brim_width", "skirt_loops", "raft_layers", "seam_position", "ironing_type", "fuzzy_skin",
    "outer_wall_speed", "inner_wall_speed", "sparse_infill_speed", "initial_layer_speed", "travel_speed",
    "default_acceleration", "filament_type", "filament_colour", "filament_diameter", "nozzle_temperature",
    "nozzle_temperature_initial_layer", "hot_plate_temp", "textured_plate_temp", "cool_plate_temp",
    "fan_min_speed", "fan_max_speed", "close_fan_the_first_x_layers", "enable_prime_tower", "prime_tower_width",
    "print_sequence", "curr_bed_type", "spiral_mode", "xy_hole_compensation", "xy_contour_compensation",
    "elefant_foot_compensation", "detect_thin_wall", "bridge_flow", "reduce_infill_retraction",
    "enable_arc_fitting", "resolution", "wall_generator", "flush_into_infill", "flush_into_objects",
]
TIPOS_DE_PARTE = {"normal_part": "peça normal", "negative_part": "peça negativa", "modifier_part": "modificador",
                  "support_blocker": "bloqueador de suporte", "support_enforcer": "reforço de suporte"}


class ErroTresMF(Exception):
    """O arquivo não é um 3MF legível ou falta uma parte essencial."""


def _sem_ns(tag):
    return tag.split("}", 1)[-1]


def texto_simples(bruto, limite=400):
    """Descrição do autor (pode vir com HTML escapado duas vezes) -> texto simples curto."""
    t = bruto or ""
    for _ in range(3):
        novo = html.unescape(t)
        if novo == t:
            break
        t = novo
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:limite] + ("..." if len(t) > limite else "")


def metadados_do_modelo(xml_texto):
    raiz = ET.fromstring(xml_texto)
    dados = {}
    for m in raiz.iter():
        if _sem_ns(m.tag) == "metadata" and m.get("name"):
            dados[m.get("name")] = (m.text or "").strip()
    if "Description" in dados:
        dados["Description"] = texto_simples(dados["Description"])
    itens = []
    for it in raiz.iter():
        if _sem_ns(it.tag) == "item":
            itens.append({"objeto": it.get("objectid"), "transformacao": it.get("transform"), "imprimivel": it.get("printable")})
    return dados, itens


def escala_da_transformacao(transformacao):
    """Fator de escala (média dos comprimentos dos eixos) de uma transformação 3MF de 12 números; None se ausente."""
    if not transformacao:
        return None
    n = [float(x) for x in transformacao.split()]
    if len(n) != 12:
        return None
    eixos = [(n[0] ** 2 + n[1] ** 2 + n[2] ** 2) ** 0.5, (n[3] ** 2 + n[4] ** 2 + n[5] ** 2) ** 0.5, (n[6] ** 2 + n[7] ** 2 + n[8] ** 2) ** 0.5]
    return round(sum(eixos) / 3, 4)


def estatistica_da_malha(z, caminho):
    """(vértices, triângulos, caixa [x,y,z] em mm) de um arquivo .model, lido em fluxo (arquivos chegam a dezenas de MB)."""
    vertices = triangulos = 0
    minimos = [float("inf")] * 3
    maximos = [float("-inf")] * 3
    with z.open(caminho) as f:
        for _, e in ET.iterparse(f, events=("end",)):
            t = _sem_ns(e.tag)
            if t == "vertex":
                vertices += 1
                for i, c in enumerate(("x", "y", "z")):
                    v = float(e.get(c))
                    minimos[i] = min(minimos[i], v)
                    maximos[i] = max(maximos[i], v)
            elif t == "triangle":
                triangulos += 1
            if t in ("vertex", "triangle"):
                e.clear()
    caixa = [round(maximos[i] - minimos[i], 3) for i in range(3)] if vertices else [0, 0, 0]
    return vertices, triangulos, caixa


def estatistica_das_malhas_embutidas(z, caminho="3D/3dmodel.model"):
    """Por objeto: (id, vértices, triângulos, caixa) das malhas gravadas dentro do próprio 3dmodel.model (alguns 3MF não usam 3D/Objects/)."""
    resultado, atual = [], None
    with z.open(caminho) as f:
        for evento, e in ET.iterparse(f, events=("start", "end")):
            t = _sem_ns(e.tag)
            if evento == "start" and t == "object":
                atual = {"id": e.get("id"), "v": 0, "t": 0, "min": [float("inf")] * 3, "max": [float("-inf")] * 3}
            elif evento == "end" and atual is not None:
                if t == "vertex":
                    atual["v"] += 1
                    for i, c in enumerate(("x", "y", "z")):
                        v = float(e.get(c))
                        atual["min"][i] = min(atual["min"][i], v)
                        atual["max"][i] = max(atual["max"][i], v)
                    e.clear()
                elif t == "triangle":
                    atual["t"] += 1
                    e.clear()
                elif t == "object":
                    if atual["v"]:
                        resultado.append({"arquivo": f"{caminho}#objeto {atual['id']}", "vertices": atual["v"], "triangulos": atual["t"],
                                          "caixa_mm": [round(atual["max"][i] - atual["min"][i], 3) for i in range(3)]})
                    atual = None
    return resultado


def configuracao_dos_objetos(xml_texto):
    """Objetos, partes (com tipo), placas e sobrescritas por objeto do model_settings.config."""
    raiz = ET.fromstring(xml_texto)
    objetos, placas = [], []
    for o in raiz.findall("object"):
        meta = {m.get("key"): m.get("value") for m in o.findall("metadata") if m.get("key")}
        partes = []
        for p in o.findall("part"):
            pm = {m.get("key"): m.get("value") for m in p.findall("metadata") if m.get("key")}
            partes.append({"id": p.get("id"), "tipo": TIPOS_DE_PARTE.get(p.get("subtype"), p.get("subtype")),
                           "nome": pm.get("name"), "extrusora": pm.get("extruder"),
                           "sobrescritas": {k: v for k, v in pm.items() if k not in ("name", "matrix", "extruder") and not k.startswith("source_")}})
        objetos.append({"id": o.get("id"), "nome": meta.get("name"), "extrusora": meta.get("extruder"),
                        "sobrescritas": {k: v for k, v in meta.items() if k not in ("name", "extruder")}, "partes": partes})
    for p in raiz.findall("plate"):
        pm = {m.get("key"): m.get("value") for m in p.findall("metadata") if m.get("key")}
        placas.append({"id": pm.get("plater_id"), "nome": pm.get("plater_name") or "", "objetos": [
            m.get("value") for i in p.findall("model_instance") for m in i.findall("metadata") if m.get("key") == "object_id"]})
    return objetos, placas


def informacao_de_fatiamento(xml_texto):
    raiz = ET.fromstring(xml_texto)
    placas = []
    for p in raiz.findall("plate"):
        meta = {m.get("key"): m.get("value") for m in p.findall("metadata")}
        placas.append({
            "indice": meta.get("index"), "modelo_da_impressora": meta.get("printer_model_id"), "bico": meta.get("nozzle_diameters"),
            "tempo_estimado_s": meta.get("prediction"), "peso_g": meta.get("weight"), "usa_suporte": meta.get("support_used"),
            "filamentos": [{k: f.get(k) for k in ("id", "type", "color", "used_m", "used_g")} for f in p.findall("filament")],
            "avisos": [w.get("msg") for w in p.findall("warning")]})
    return placas


def codigo_por_camada(xml_texto):
    """Trocas de cor, pausas e códigos G personalizados por altura (custom_gcode_per_layer.xml)."""
    raiz = ET.fromstring(xml_texto)
    eventos = []
    for placa in raiz.iter("plate"):
        for c in placa.findall("layer"):
            eventos.append({"altura_mm": c.get("top_z"), "tipo": c.get("type"), "extrusora": c.get("extruder"),
                            "cor": c.get("color"), "mensagem": c.get("message"), "codigo": (c.get("gcode") or "")[:60]})
    return eventos


def estudar(caminho, com_malha=True):
    caminho = Path(caminho)
    if not caminho.is_file():
        raise ErroTresMF(f"arquivo não encontrado: {caminho}")
    try:
        z = zipfile.ZipFile(caminho)
    except zipfile.BadZipFile as erro:
        raise ErroTresMF(f"não é um 3MF (zip) válido: {erro}") from erro
    with z:                                   # fecha o arquivo também em caso de erro (no Windows o arquivo ficaria travado)
        return _estudar_aberto(z, caminho, com_malha)


def _estudar_aberto(z, caminho, com_malha):
    nomes = z.namelist()
    if "3D/3dmodel.model" not in nomes:
        raise ErroTresMF("falta 3D/3dmodel.model: não é um 3MF")
    meta, itens = metadados_do_modelo(z.read("3D/3dmodel.model").decode("utf-8"))
    r = {"arquivo": caminho.name, "tamanho_bytes": caminho.stat().st_size, "metadados": meta, "itens_de_construcao": itens}
    for i in r["itens_de_construcao"]:
        i["escala"] = escala_da_transformacao(i["transformacao"])
    r["conteudo"] = {"imagens_do_autor": sum(1 for n in nomes if n.startswith("Auxiliaries/Model Pictures")),
                     "gcode_incluido": any(n.endswith(".gcode") for n in nomes),
                     "arquivos": len(nomes)}
    if "Metadata/model_settings.config" in nomes:
        r["objetos"], r["placas"] = configuracao_dos_objetos(z.read("Metadata/model_settings.config").decode("utf-8"))
    if "Metadata/slice_info.config" in nomes:
        r["fatiamento_do_autor"] = informacao_de_fatiamento(z.read("Metadata/slice_info.config").decode("utf-8"))
    r["codigo_por_camada"] = (codigo_por_camada(z.read("Metadata/custom_gcode_per_layer.xml").decode("utf-8"))
                              if "Metadata/custom_gcode_per_layer.xml" in nomes else None)
    if "Metadata/project_settings.config" in nomes:
        todas = json.loads(z.read("Metadata/project_settings.config").decode("utf-8"))
        r["parametros_total"] = len(todas)
        r["configuracoes"] = {k: todas[k] for k in CHAVES_PRINCIPAIS if k in todas}
        r["_todas_as_configuracoes"] = todas
    if com_malha:
        malhas = []
        for n in nomes:
            if n.startswith("3D/Objects/") and n.endswith(".model"):
                v, t, caixa = estatistica_da_malha(z, n)
                malhas.append({"arquivo": n, "vertices": v, "triangulos": t, "caixa_mm": caixa})
        malhas += estatistica_das_malhas_embutidas(z)
        r["malhas"] = malhas
    return r


def resumo_em_texto(r):
    m = r["metadados"]
    linhas = [f"Arquivo: {r['arquivo']} ({r['tamanho_bytes'] / 1e6:.2f} MB)",
              f"Título: {m.get('Title', '?')} | Autor: {m.get('Designer', '?')} | Licença: {m.get('License', '?')} | Origem: {m.get('Origin', '?')}",
              f"Criado: {m.get('CreationDate', '?')} | Programa: {m.get('Application', '?')} | Perfil: {m.get('ProfileTitle', '?')}",
              f"Descrição do autor: {m.get('Description', '') or '(vazia)'}"]
    for o in r.get("objetos", []):
        linhas.append(f"Objeto {o['id']} '{o['nome']}' (extrusora {o['extrusora']}): " + ", ".join(
            f"{p['tipo']} '{p['nome']}'" for p in o["partes"]) + (f" | sobrescritas: {o['sobrescritas']}" if o["sobrescritas"] else ""))
    linhas.append(f"Placas: {len(r.get('placas', []))} | itens de construção: {len(r['itens_de_construcao'])} | escalas: {[i['escala'] for i in r['itens_de_construcao']]}")
    for p in r.get("fatiamento_do_autor", []):
        linhas.append(f"Fatiamento do autor, placa {p['indice']}: impressora {p['modelo_da_impressora']}, bico {p['bico']}, {p['peso_g']} g, "
                      f"{p['tempo_estimado_s']} s, suporte {p['usa_suporte']}, filamentos {p['filamentos']}, avisos {p['avisos']}")
    linhas.append(f"Código por camada (troca de cor/pausa): {r['codigo_por_camada'] if r['codigo_por_camada'] is not None else 'nenhum'}")
    for k, v in r.get("configuracoes", {}).items():
        linhas.append(f"  {k}: {v}")
    for mm in r.get("malhas", []):
        linhas.append(f"Malha {mm['arquivo']}: {mm['triangulos']} triângulos, caixa {mm['caixa_mm']} mm")
    return "\n".join(linhas)


def principal(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("arquivo", type=Path)
    p.add_argument("--json", type=Path, help="grava o estudo completo em JSON")
    p.add_argument("--sem-malha", action="store_true")
    args = p.parse_args(argv)
    logging.basicConfig(level=logging.WARNING, stream=sys.stderr,
                        format='{"nivel":"%(levelname)s","mensagem":"%(message)s","correlacao":"' + uuid.uuid4().hex[:8] + '"}')
    try:
        r = estudar(args.arquivo, com_malha=not args.sem_malha)
    except (ErroTresMF, ET.ParseError, json.JSONDecodeError, KeyError) as erro:
        log.error("falha ao estudar o 3MF: %s", erro)
        print(f"Não foi possível ler o 3MF: {erro}", file=sys.stderr)
        return 2
    print(resumo_em_texto(r))
    if args.json:
        args.json.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
