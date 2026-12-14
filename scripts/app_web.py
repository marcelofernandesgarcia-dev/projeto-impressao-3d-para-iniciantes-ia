"""Servidor web local (Fase 1 — MVP Iniciante) para o projeto impressao-3d-ia.

Usa apenas a biblioteca padrão do Python 3.12.
Executa: python scripts/app_web.py [--port 8765]
"""

import argparse
import json
import mimetypes
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagnostico  # noqa: E402
import preflight  # noqa: E402
import tradutor_erros  # noqa: E402

MODELOS_INICIANTES = [
    {
        "id": "placa_teste",
        "nome": "Placa de Teste com Texto",
        "descricao": "Ideal para primeira peça: valida medidas, parede e gravação de texto.",
        "defaults": {
            "comprimento": 150,
            "largura": 50,
            "espessura": 3.0,
            "parede_mm": 2.0,
            "altura_relevo": 1.0,
            "texto": "TESTE",
        },
        "usa_troca_cor": False,
    },
    {
        "id": "chaveiro_robozinho_placa_v2",
        "nome": "Chaveiro Escudo v2 (Duas Cores)",
        "descricao": "Chaveiro com pausa de camada para troca de cor na A1 mini.",
        "defaults": {
            "comprimento": 44,
            "largura": 50,
            "espessura": 3.6,
            "parede_mm": 2.0,
            "altura_base": 2.4,
            "altura_relevo": 1.2,
            "texto": "",
        },
        "usa_troca_cor": True,
    },
    {
        "id": "calibracao_folga",
        "nome": "Placa de Calibração de Folga",
        "descricao": "Pinos e soquetes para descobrir a folga ideal da sua impressora.",
        "defaults": {
            "comprimento": 80,
            "largura": 40,
            "espessura": 4.0,
            "parede_mm": 2.0,
            "altura_relevo": 0.8,
            "texto": "",
        },
        "usa_troca_cor": False,
    },
]


def carregar_cfg():
    return json.loads((RAIZ / "config" / "projeto.json").read_text(encoding="utf-8"))


def validar_guardrails_preventivos(parametros, cfg):
    """Valida parâmetros no formulário antes de chamar o OpenSCAD."""
    falhas_raw = []
    regras_cfg = cfg.get("regras", {})
    vol_x, vol_y, vol_z = cfg.get("impressora", {}).get("volume_mm", [180, 180, 180])
    parede_min = regras_cfg.get("parede_minima_mm", 1.2)
    camada_min = regras_cfg.get("camada_cor_min_mm", 0.8)

    comp = float(parametros.get("comprimento", 0) or 0)
    larg = float(parametros.get("largura", 0) or 0)
    esp = float(parametros.get("espessura", 0) or 0)
    parede = float(parametros.get("parede_mm", parede_min) or 0)
    relevo = parametros.get("altura_relevo")

    if comp > vol_x or larg > vol_y or esp > vol_z:
        falhas_raw.append(
            f"[formulario] volume: mede {comp:g} x {larg:g} x {esp:g} mm, excede {vol_x} x {vol_y} x {vol_z} mm"
        )
    if parede < parede_min:
        falhas_raw.append(
            f"[formulario] parede com {parede:g} mm, abaixo do mínimo de {parede_min:g} mm"
        )
    if relevo is not None and float(relevo) > 0 and float(relevo) < camada_min:
        falhas_raw.append(
            f"[formulario] camada de cor com {float(relevo):g} mm, abaixo do mínimo de {camada_min:g} mm"
        )

    return tradutor_erros.traduzir_lista_falhas(falhas_raw, cfg)


def montar_payload_config(cfg):
    regras_cfg = cfg.get("regras", {})
    return {
        "impressora": cfg.get("impressora", {}),
        "limites": {
            "parede_minima_mm": regras_cfg.get("parede_minima_mm", 1.2),
            "camada_cor_min_mm": regras_cfg.get("camada_cor_min_mm", 0.8),
            "angulo_balanco_max_graus": regras_cfg.get("angulo_balanco_max_graus", 45),
        },
        "presets_resistencia": [
            {"id": "decorativa", "rotulo": "Decorativa (1.2 mm)", "parede_mm": regras_cfg.get("parede_minima_mm", 1.2)},
            {"id": "diaria", "rotulo": "Uso diário (2.0 mm)", "parede_mm": 2.0},
            {"id": "reforcada", "rotulo": "Reforçada (3.2 mm)", "parede_mm": 3.2},
        ],
        "folgas_encaixe_mm": regras_cfg.get("folgas_encaixe_mm", {}),
        "perfis_objetivo": list(preflight.PERFIS_OBJETIVO.values()),
        "modelos": MODELOS_INICIANTES,
    }


def salvar_conjunto_local(modelo, parametros):
    """Salva parâmetros em params/<modelo>.local.json (fora do Git) sob '_web_atual'."""
    caminho_local = RAIZ / "params" / f"{modelo}.local.json"
    dados = {"fileFormatVersion": "1", "parameterSets": {}}
    if caminho_local.exists():
        try:
            dados = json.loads(caminho_local.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    dados.setdefault("parameterSets", {})
    # Filtra apenas chaves aceitas pelo .scad de acordo com o conjunto padrão ou texto/altura
    limpos = {}
    for k, v in parametros.items():
        if v != "" and v is not None and k != "parede_mm":
            limpos[k] = v
    if modelo == "placa_teste":
        # placa_teste.scad usa texto, comprimento, etc.
        pass
    dados["parameterSets"]["_web_atual"] = limpos
    caminho_local.write_text(json.dumps(dados, indent=2, ensure_ascii=False), encoding="utf-8")


def ler_ultimo_manifesto(modelo):
    caminho = RAIZ / "stl" / "manifesto.json"
    if not caminho.exists():
        return None
    lista = json.loads(caminho.read_text(encoding="utf-8"))
    for item in reversed(lista):
        if item.get("modelo") == modelo:
            return item
    return None


def executar_validacao(payload, cfg):
    modelo = payload.get("modelo", "placa_teste")
    parametros = payload.get("parametros", {})
    ignorar_guardrails = bool(payload.get("ignorar_guardrails", False))
    altura_troca = payload.get("altura_troca_mm")
    altura_camada = payload.get("altura_camada_mm")
    perfil_objetivo = payload.get("perfil_objetivo", "equilibrada")

    if not ignorar_guardrails:
        erros_form = validar_guardrails_preventivos(parametros, cfg)
        if erros_form:
            return {
                "ok": False,
                "origem": "guardrail_formulario",
                "erros_traduzidos": erros_form,
                "preflight": None,
                "png": None,
            }

    salvar_conjunto_local(modelo, parametros)
    proc = subprocess.run(
        [sys.executable, str(RAIZ / "scripts" / "ciclo.py"), modelo, "--conjunto", "_web_atual"],
        cwd=str(RAIZ),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    manifesto = ler_ultimo_manifesto(modelo) or {}
    partes = manifesto.get("partes") or []
    medidas = partes[0]["medidas_mm"] if partes else [
        float(parametros.get("comprimento", 0) or 0),
        float(parametros.get("largura", 0) or 0),
        float(parametros.get("espessura", 0) or 0),
    ]
    balanco = max((p.get("balanco_mm2", 0) for p in partes), default=0.0)
    png_rel = manifesto.get("png")
    if png_rel:
        png_path = Path(png_rel)
        if png_path.is_absolute() and png_path.is_relative_to(RAIZ):
            png_rel = "/" + png_path.relative_to(RAIZ).as_posix()
        elif not str(png_rel).startswith("/"):
            png_rel = "/" + str(png_rel).replace("\\", "/")

    if proc.returncode != 0:
        falhas = manifesto.get("falhas") or [proc.stderr.strip() or proc.stdout.strip() or "Falha no ciclo.py"]
        return {
            "ok": False,
            "origem": "ciclo_py",
            "codigo_saida": proc.returncode,
            "erros_traduzidos": tradutor_erros.traduzir_lista_falhas(falhas, cfg),
            "preflight": None,
            "png": png_rel,
        }

    altura_troca_val = float(altura_troca) if altura_troca not in (None, "", 0, "0") else None
    altura_camada_val = float(altura_camada) if altura_camada not in (None, "", 0, "0") else None
    cartao = preflight.gerar_cartao_preflight(
        modelo=modelo,
        medidas_mm=medidas,
        balanco_mm2=balanco,
        cfg=cfg,
        altura_troca_mm=altura_troca_val,
        altura_camada_mm=altura_camada_val,
        perfil_objetivo=perfil_objetivo,
    )
    return {
        "ok": True,
        "origem": "ciclo_py",
        "codigo_saida": 0,
        "erros_traduzidos": [],
        "preflight": cartao,
        "png": png_rel,
        "partes": partes,
    }


class Handler(BaseHTTPRequestHandler):
    def _enviar_json(self, dados, status=200):
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def _enviar_arquivo(self, caminho):
        if not caminho.exists() or not caminho.is_file():
            self.send_error(404, "Arquivo não encontrado")
            return
        mime, _ = mimetypes.guess_type(str(caminho))
        dados = caminho.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mime or "application/octet-stream")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        parsed = urlparse(self.path)
        rota = unquote(parsed.path)
        if rota == "/" or rota == "/index.html":
            self._enviar_arquivo(RAIZ / "web" / "index.html")
        elif rota == "/api/config":
            self._enviar_json(montar_payload_config(carregar_cfg()))
        elif rota == "/api/diagnostico":
            self._enviar_json({
                "sintomas": diagnostico.SINTOMAS_FISICOS,
                "erros_ebook": diagnostico.carregar_erros_ebook(RAIZ / "ebook" / "erros.json"),
            })
        elif rota.startswith("/stl/"):
            rel = rota.lstrip("/")
            alvo = (RAIZ / rel).resolve()
            stl_dir = (RAIZ / "stl").resolve()
            if stl_dir not in alvo.parents and alvo != stl_dir:
                self.send_error(403, "Acesso negado")
                return
            self._enviar_arquivo(alvo)
        elif parsed.path == "/api/calibrar":
            tamanho = int(self.headers.get("Content-Length", 0))
            bruto = self.rfile.read(tamanho)
            try:
                payload = json.loads(bruto.decode("utf-8"))
                folgas = diagnostico.atualizar_folgas_projeto(RAIZ / "config" / "projeto.json", payload.get("folgas", {}))
                self._enviar_json({"ok": True, "folgas_encaixe_mm": folgas}, 200)
            except Exception as exc:
                self._enviar_json({"ok": False, "erro": str(exc)}, 400)
        else:
            self.send_error(404, "Rota não encontrada")

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/validar":
            tamanho = int(self.headers.get("Content-Length", 0))
            bruto = self.rfile.read(tamanho)
            try:
                payload = json.loads(bruto.decode("utf-8"))
                resposta = executar_validacao(payload, carregar_cfg())
                self._enviar_json(resposta, 200)
            except Exception as exc:
                self._enviar_json({"ok": False, "erro": str(exc)}, 400)
        elif parsed.path == "/api/calibrar":
            tamanho = int(self.headers.get("Content-Length", 0))
            bruto = self.rfile.read(tamanho)
            try:
                payload = json.loads(bruto.decode("utf-8"))
                folgas = diagnostico.atualizar_folgas_projeto(RAIZ / "config" / "projeto.json", payload.get("folgas", {}))
                self._enviar_json({"ok": True, "folgas_encaixe_mm": folgas}, 200)
            except Exception as exc:
                self._enviar_json({"ok": False, "erro": str(exc)}, 400)
        else:
            self.send_error(404, "Rota não encontrada")

    def log_message(self, fmt, *args):
        return


def main():
    parser = argparse.ArgumentParser(description="Servidor web local do impressao-3d-ia")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    servidor = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Aplicativo impressao-3d-ia ativo em http://{args.host}:{args.port}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
