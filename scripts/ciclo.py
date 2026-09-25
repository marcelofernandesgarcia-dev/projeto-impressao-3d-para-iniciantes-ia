"""Ciclo de modelagem: .scad -> STL e PNG -> verificação -> manifesto.

Uso:
    python scripts/ciclo.py placa_teste
    python scripts/ciclo.py placa_teste --conjunto escareado_8mm     (deve reprovar)
    python scripts/ciclo.py grade_furos --comparar-motores

Códigos de saída: 0 ok; 1 verificação reprovada; 2 configuração ou uso inválido; 3 falha do OpenSCAD.
Somente biblioteca padrão do Python.
"""

import argparse
import hashlib
import json
import logging
import os
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import componentes  # noqa: E402
import espacial  # noqa: E402
import malha  # noqa: E402
import referencias  # noqa: E402
import regras  # noqa: E402
import requisitos as requisitos_mod  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
OK, REPROVADO, ERRO_USO, ERRO_OPENSCAD = 0, 1, 2, 3

log = logging.getLogger("ciclo")


class ErroOpenScad(RuntimeError):
    """O OpenSCAD falhou, expirou ou não gerou geometria."""


class FormatoJson(logging.Formatter):
    """Log estruturado: nível, mensagem, contexto e identificador de correlação."""

    def __init__(self, correlacao):
        super().__init__()
        self.correlacao = correlacao

    def format(self, registro):
        linha = {
            "nivel": registro.levelname,
            "mensagem": registro.getMessage(),
            "correlacao": self.correlacao,
        }
        linha.update(getattr(registro, "contexto", {}))
        return json.dumps(linha, ensure_ascii=False)


def configurar_log(correlacao):
    manipulador = logging.StreamHandler(sys.stderr)
    manipulador.setFormatter(FormatoJson(correlacao))
    log.handlers = [manipulador]
    log.setLevel(logging.INFO)


def carregar_json(caminho):
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError as erro:
        raise regras.ErroConfiguracao(f"arquivo não encontrado: {caminho}") from erro
    except json.JSONDecodeError as erro:
        raise regras.ErroConfiguracao(f"JSON inválido em {caminho}: {erro}") from erro


def ambiente_openscad(executavel):
    """Aponta o Fontconfig para a configuração que acompanha o OpenSCAD."""
    ambiente = dict(os.environ)
    conf = Path(executavel).parent / "fonts" / "fonts.conf"
    if conf.exists():
        ambiente["FONTCONFIG_FILE"] = str(conf)
    return ambiente


def executar_openscad(cfg, argumentos):
    executavel = cfg["openscad"]["executavel"]
    limite = cfg["openscad"].get("tempo_limite_segundos", 300)
    try:
        proc = subprocess.Popen(
            [executavel, *argumentos],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace", env=ambiente_openscad(executavel),
        )
    except FileNotFoundError as erro:
        raise ErroOpenScad(f"OpenSCAD não encontrado em {executavel}") from erro
    try:
        stdout, stderr = proc.communicate(timeout=limite)
    except subprocess.TimeoutExpired as erro:
        # No Windows, openscad.com é um envoltório que abre openscad.exe: matar só o pai deixa o filho
        # rodando e segurando a saída. taskkill /T encerra a árvore inteira.
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True, check=False)
        proc.communicate()
        raise ErroOpenScad(f"OpenSCAD excedeu {limite} s e foi interrompido") from erro
    return proc.returncode, (stdout or "") + (stderr or "")


def versao_openscad(cfg):
    _, saida = executar_openscad(cfg, ["--version"])
    return saida.strip().splitlines()[0] if saida.strip() else "desconhecida"


def linhas_de_erro(saida):
    return [l.strip() for l in saida.splitlines() if l.strip().startswith(("ERROR", "WARNING"))]


def sha256_arquivo(caminho):
    resumo = hashlib.sha256()
    with open(caminho, "rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(1 << 20), b""):
            resumo.update(bloco)
    return resumo.hexdigest()


def valor_scad(valor):
    """Converte um valor JSON em literal OpenSCAD para usar em -D (bool, número, texto, lista)."""
    if isinstance(valor, bool):
        return "true" if valor else "false"
    if isinstance(valor, (int, float)):
        return repr(valor)
    if isinstance(valor, str):
        return '"' + valor.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(valor, (list, tuple)):
        return "[" + ",".join(valor_scad(v) for v in valor) + "]"
    raise regras.ErroConfiguracao(f"valor não suportado em conjunto de parâmetros: {valor!r}")


def definicoes_do_conjunto(modelo, conjunto):
    """Argumentos -D de um conjunto de params/<modelo>.json.

    Não usa -p/-P do OpenSCAD: ele só aplica variáveis com valor literal e IGNORA EM SILÊNCIO as demais
    (por exemplo `folga_lado = folga_encaixe / 2`). Com -D todo valor do conjunto é aplicado ao modelo.
    """
    parametros = RAIZ / "params" / f"{modelo}.json"
    local = RAIZ / "params" / f"{modelo}.local.json"          # fora do Git: dados pessoais (ex.: nomes de familiares)
    if not parametros.exists() and not local.exists():
        raise regras.ErroConfiguracao(f"conjunto '{conjunto}' pedido, mas {parametros} não existe")
    versionados = carregar_json(parametros).get("parameterSets", {}) if parametros.exists() else {}
    locais = carregar_json(local).get("parameterSets", {}) if local.exists() else {}
    valores = regras.resolver_conjunto(conjunto, versionados, locais)
    argumentos = []
    for nome, valor in valores.items():
        argumentos += ["-D", f"{nome}={valor_scad(valor)}"]
    return argumentos


def gerar_parte(cfg, modelo, parte, motor, conjunto, saida, calcular_estabilidade=False):
    """Gera o STL de uma parte e devolve suas medidas, lidas do resumo JSON do OpenSCAD."""
    nome = modelo if parte == "tudo" else f"{modelo}_{parte}"
    if motor != cfg["openscad"]["motor_padrao"]:
        nome += f"_{motor}"
    stl = saida / f"{nome}.stl"
    resumo = saida / f"{nome}.resumo.json"
    argumentos = [
        f"--backend={motor}", "--export-format", "binstl", "--hardwarnings",
        "--summary", "all", "--summary-file", str(resumo),
    ]
    if conjunto:
        argumentos += definicoes_do_conjunto(modelo, conjunto)
    argumentos += ["-D", f'parte="{parte}"']          # por último: a parte pedida sempre vale
    argumentos += ["-o", str(stl), str(RAIZ / "modelos" / f"{modelo}.scad")]

    inicio = time.perf_counter()
    codigo, texto = executar_openscad(cfg, argumentos)
    duracao_ms = round((time.perf_counter() - inicio) * 1000)
    if codigo != 0:
        detalhe = "; ".join(linhas_de_erro(texto)[:2]) or texto.strip()[-200:]
        raise ErroOpenScad(f"[{parte}/{motor}] OpenSCAD retornou {codigo}: {detalhe}")
    try:
        geometria = carregar_json(resumo)["geometry"]
        medidas = geometria["bounding_box"]["size"]
        facetas = geometria.get("facets")
    except (regras.ErroConfiguracao, KeyError, TypeError) as erro:
        raise ErroOpenScad(f"[{parte}/{motor}] o OpenSCAD não gerou geometria mensurável") from erro
    try:
        triangulos = malha.ler_stl_binario(stl)
        volume = round(malha.volume_de_triangulos(triangulos), 3)
        balanco = round(malha.area_em_balanco(triangulos, cfg["regras"]["angulo_balanco_max_graus"]), 3)
        topologia = malha.analisar_topologia(triangulos)
        estabilidade = malha.estabilidade_em_pe(triangulos) if calcular_estabilidade else None
    except malha.ErroMalha as erro:
        raise ErroOpenScad(f"[{parte}/{motor}] STL gerado é ilegível: {erro}") from erro
    resultado = {
        "parte": parte, "motor": motor, "arquivo": str(stl.relative_to(RAIZ) if stl.is_relative_to(RAIZ) else stl),
        "medidas_mm": [round(m, 3) for m in medidas], "volume_mm3": volume, "balanco_mm2": balanco, "componentes": topologia["componentes"],
        "arestas_abertas": topologia["arestas_abertas"], "arestas_nao_manifold": topologia["arestas_nao_manifold"],
        "facetas": facetas,
        "duracao_ms": duracao_ms, "sha256": sha256_arquivo(stl),
    }
    if estabilidade is not None:
        resultado["angulo_tombamento_graus"] = round(estabilidade["angulo_tombamento_graus"], 2)
        resultado["margem_apoio_mm"] = round(estabilidade["margem_mm"], 2)
        resultado["altura_centro_massa_mm"] = round(estabilidade["altura_cm_mm"], 2)
    return resultado


def gerar_png(cfg, modelo, conjunto, motor, saida):
    png = saida / f"{modelo}.png"
    argumentos = [f"--backend={motor}", "--imgsize=1280,960", "--autocenter", "--viewall",
                  "--camera=0,0,0,55,0,25,500"]
    if conjunto:
        argumentos += definicoes_do_conjunto(modelo, conjunto)
    argumentos += ["-o", str(png), str(RAIZ / "modelos" / f"{modelo}.scad")]
    codigo, texto = executar_openscad(cfg, argumentos)
    if codigo != 0 or not png.exists():
        raise ErroOpenScad(f"PNG não gerado: {'; '.join(linhas_de_erro(texto)[:2]) or codigo}")
    return str(png)


def verificar(cfg, resultado, esperado):
    """Aplica as regras puras a uma parte gerada. Devolve a lista de resultados."""
    tolerancia = cfg["regras"]["tolerancia_mm"]
    imprimivel, medidas_esperadas, componentes = True, None, None
    if esperado and resultado["parte"] in esperado:
        medidas_esperadas, imprimivel = regras.normalizar_esperado(esperado[resultado["parte"]])
        componentes = regras.componentes_esperados(esperado[resultado["parte"]])
    verificacoes = []
    if "angulo_tombamento_graus" in resultado:
        verificacoes.append(("estabilidade", regras.estabilidade_aceitavel(
            resultado["angulo_tombamento_graus"], cfg["regras"]["angulo_tombamento_min_graus"])))
    if esperado and resultado["parte"] in esperado and regras.camada_de_cor_esperada(esperado[resultado["parte"]]):
        verificacoes.append(("camada de cor", regras.camada_de_cor_aceitavel(
            resultado["medidas_mm"][2], cfg["regras"]["camada_cor_min_mm"])))
    if componentes is not None:
        verificacoes.append(("pecas", regras.componentes_conferem(resultado["componentes"], componentes)))
    if imprimivel:
        verificacoes.append(("malha", regras.malha_fechada(resultado)))
        verificacoes.append(("volume", regras.cabe_no_volume(resultado["medidas_mm"], cfg["impressora"]["volume_mm"])))
        verificacoes.append(("balanco", regras.balanco_aceitavel(
            resultado["balanco_mm2"], cfg["regras"]["balanco_area_tolerada_mm2"], cfg["regras"]["angulo_balanco_max_graus"])))
    else:
        verificacoes.append(("volume", regras.Resultado(True, "vista de conferência, não vai à impressora; volume não verificado")))
    if medidas_esperadas is not None:
        verificacoes.append(("medidas", regras.dimensoes_conferem(resultado["medidas_mm"], medidas_esperadas, tolerancia)))
    return verificacoes


def carregar_meta(modelo):
    """Maturidade e criticidade do modelo (params/<modelo>.meta.json), ou None se o arquivo não existe."""
    caminho = RAIZ / "params" / f"{modelo}.meta.json"
    if not caminho.exists():
        return None
    return regras.normalizar_meta(carregar_json(caminho))


def verificar_meta(cfg, modelo):
    """Devolve (meta, resultado): o modelo precisa declarar maturidade e criticidade, e o rótulo tem de ser permitido."""
    meta = carregar_meta(modelo)
    if meta is None:
        return None, regras.Resultado(False, f"params/{modelo}.meta.json ausente: declare maturidade (M0 a M5) e "
                                             "criticidade (C0 a C3) do modelo")
    tabela = cfg.get("maturidade", {}).get("produto_minimo")
    regras.validar_tabela_produto_minimo(tabela)
    faltando = [n for n in meta.get("referencias", []) if not referencias.nota_arquivada(n, RAIZ)]
    if faltando:
        return meta, regras.Resultado(False, "referência(s) não arquivada(s) no cofre: " + ", ".join(faltando)
                                      + " (arquive com scripts/referencias.py)")
    return meta, regras.rotulo_permitido(meta, tabela)


def executar_requisitos(cfg, modelo, resultados, motor_nome, meta, falhas):
    """Executa os requisitos de params/<modelo>.requisitos.json (se existir). Acrescenta as falhas à lista `falhas`."""
    caminho = RAIZ / "params" / f"{modelo}.requisitos.json"
    if not caminho.exists():
        return []
    lista = requisitos_mod.validar_requisitos(carregar_json(caminho))
    partes = {}
    for r in resultados:
        if r["motor"] == motor_nome:
            arquivo = Path(r["arquivo"])
            partes[r["parte"]] = arquivo if arquivo.is_absolute() else RAIZ / arquivo
    ajustes = cfg.get("espacial", {})
    motor = espacial.Motor(lambda argumentos: executar_openscad(cfg, argumentos),
                           ajustes.get("tolerancia_interseccao_mm3", 1.0))
    catalogo = componentes.carregar_catalogo()
    resultado = espacial.verificar_requisitos(lista, partes, motor, catalogo, ajustes.get("passo_maximo_mm", 1.0),
                                              ajustes.get("passo_maximo_graus", 1.0))
    falhas.extend(espacial.falhas_dos_requisitos(resultado))
    if meta is not None:
        veredito = espacial.maturidade_sustentada(meta["maturidade"], {r["id"]: r["estado"] for r in resultado},
                                                  {r["id"]: r["metodo"] for r in resultado})
        if not veredito.ok:
            falhas.append(f"[maturidade] {veredito.mensagem}")
    return resultado


def registrar_manifesto(caminho, entrada):
    """Acrescenta a execução ao manifesto de forma atômica (escreve em temporário e substitui)."""
    historico = []
    if caminho.exists():
        try:
            historico = carregar_json(caminho)
        except regras.ErroConfiguracao:
            log.warning("manifesto ilegível; será recriado", extra={"contexto": {"arquivo": str(caminho)}})
    historico.append(entrada)
    temporario = caminho.with_suffix(".tmp")
    temporario.write_text(json.dumps(historico, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporario, caminho)


def executar(args, correlacao):
    cfg = regras.validar_configuracao(carregar_json(args.config))
    if not (RAIZ / "modelos" / f"{args.modelo}.scad").exists():
        raise regras.ErroConfiguracao(f"modelo não encontrado: modelos/{args.modelo}.scad")

    caminho_esperado = Path(args.esperado) if args.esperado else RAIZ / "params" / f"{args.modelo}.esperado.json"
    esperado = carregar_json(caminho_esperado) if caminho_esperado.exists() else None
    partes = args.partes or (list(esperado) if esperado else ["tudo"])
    motores = ["manifold", "cgal"] if args.comparar_motores else [args.motor or cfg["openscad"]["motor_padrao"]]

    saida = Path(args.saida)
    saida.mkdir(parents=True, exist_ok=True)
    log.info("início do ciclo", extra={"contexto": {"modelo": args.modelo, "partes": partes, "motores": motores}})

    resultados, falhas = [], []
    for motor in motores:
        for parte in partes:
            em_pe = bool(esperado) and parte in esperado and regras.em_pe_esperado(esperado[parte])
            resultado = gerar_parte(cfg, args.modelo, parte, motor, args.conjunto, saida, calcular_estabilidade=em_pe)
            resultado["verificacoes"] = []
            for nome, veredito in verificar(cfg, resultado, esperado):
                resultado["verificacoes"].append({"regra": nome, "ok": veredito.ok, "mensagem": veredito.mensagem})
                if not veredito.ok:
                    falhas.append(f"[{parte}/{motor}] {veredito.mensagem}")
            resultados.append(resultado)

    for parte in partes:
        somadas = regras.soma_de_partes_esperada(esperado[parte]) if esperado and parte in esperado else None
        if somadas:
            por_nome = {r["parte"]: r for r in resultados if r["motor"] == motores[0]}
            faltando = [n for n in somadas + [parte] if n not in por_nome]
            if faltando:
                falhas.append(f"[{parte}] para conferir a interferência faltam as partes: {', '.join(faltando)}")
            else:
                veredito = regras.sem_interferencia(por_nome[parte]["volume_mm3"], [por_nome[n]["volume_mm3"] for n in somadas])
                por_nome[parte]["verificacoes"].append({"regra": "interferência", "ok": veredito.ok, "mensagem": veredito.mensagem})
                if not veredito.ok:
                    falhas.append(f"[{parte}] {veredito.mensagem}")

    if args.comparar_motores:
        for parte in partes:
            par = [r for r in resultados if r["parte"] == parte]
            equivalencia = regras.motores_equivalentes(par[0]["medidas_mm"], par[1]["medidas_mm"],
                                                       cfg["regras"]["tolerancia_mm"])
            if not equivalencia.ok:
                falhas.append(f"[{parte}] motores divergem: {equivalencia.mensagem}")

    meta, veredito_meta = verificar_meta(cfg, args.modelo)
    if not veredito_meta.ok:
        falhas.append(f"[maturidade] {veredito_meta.mensagem}")

    faixas = componentes.validar_faixas(cfg.get("componentes", {}).get("faixas_plausiveis_mm"))
    verificacoes_componentes, avisos = componentes.verificar_modelo(args.modelo, faixas)
    for nome, veredito in verificacoes_componentes:
        if not veredito.ok:
            falhas.append(f"[componentes] {veredito.mensagem}")

    requisitos_resultado = executar_requisitos(cfg, args.modelo, resultados, motores[0], meta, falhas)

    png = None if args.sem_png else gerar_png(cfg, args.modelo, args.conjunto, motores[0], saida)

    entrada = {
        "id": correlacao, "data_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "modelo": args.modelo, "conjunto": args.conjunto, "versao_openscad": versao_openscad(cfg),
        "png": png, "partes": resultados, "meta": meta, "avisos": avisos, "requisitos": requisitos_resultado, "falhas": falhas, "resultado": "reprovado" if falhas else "ok",
    }
    registrar_manifesto(saida / "manifesto.json", entrada)

    for r in resultados:
        x, y, z = r["medidas_mm"]
        print(f"{r['parte']:<6} {r['motor']:<9} {x:>8g} x {y:g} x {z:g} mm  {r['facetas']} facetas  {r['duracao_ms']} ms")
    if veredito_meta.ok:
        print(f"maturidade: {veredito_meta.mensagem}")
    for aviso in avisos:
        print(f"AVISO: {aviso}")
    for r in requisitos_resultado:
        print(f"{r['id']:<4} {r['estado'].upper():<10} {r['mensagem']}")
    if falhas:
        for falha in falhas:
            print(f"FALHA: {falha}", file=sys.stderr)
        return REPROVADO
    print("OK: verificações aprovadas" + (f"; PNG em {png}" if png else ""))
    return OK


def principal(argv=None):
    analisador = argparse.ArgumentParser(description="Ciclo de modelagem 3D com verificação")
    analisador.add_argument("modelo", help="nome do arquivo em modelos/ sem a extensão")
    analisador.add_argument("--partes", nargs="+", help="partes a gerar (padrão: as do arquivo .esperado.json)")
    analisador.add_argument("--motor", choices=["manifold", "cgal"])
    analisador.add_argument("--comparar-motores", action="store_true")
    analisador.add_argument("--conjunto", help="conjunto de parâmetros em params/<modelo>.json")
    analisador.add_argument("--esperado", help="arquivo JSON com as medidas esperadas por parte")
    analisador.add_argument("--saida", default=str(RAIZ / "stl"))
    analisador.add_argument("--config", default=str(RAIZ / "config" / "projeto.json"))
    analisador.add_argument("--sem-png", action="store_true")
    args = analisador.parse_args(argv)

    correlacao = uuid.uuid4().hex[:8]
    configurar_log(correlacao)
    try:
        return executar(args, correlacao)
    except regras.ErroConfiguracao as erro:
        log.error("configuração ou uso inválido", extra={"contexto": {"detalhe": str(erro)}})
        print(f"ERRO: {erro}", file=sys.stderr)
        return ERRO_USO
    except ErroOpenScad as erro:
        log.error("falha do OpenSCAD", extra={"contexto": {"detalhe": str(erro)}})
        print(f"ERRO: {erro}", file=sys.stderr)
        return ERRO_OPENSCAD


if __name__ == "__main__":
    sys.exit(principal())
