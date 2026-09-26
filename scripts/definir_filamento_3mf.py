"""Define a cor e a observação do filamento nos projetos 3MF do Bambu Studio (um filamento por projeto, todos os objetos nele).

Lê o plano params/*.placas.json (campo "cor" de cada placa) e ajusta, em stl/placas/<nome da placa>.3mf,
Metadata/project_settings.config: filament_colour, filament_multi_colour e filament_notes. Não troca o tipo nem o perfil do filamento
(perfil de filamento translúcido: escolher na interface, conforme o carretel do usuário). Confere que todos os objetos do projeto
usam o filamento 1. Só biblioteca padrão.

Uso: python scripts/definir_filamento_3mf.py params/letreiro_familia_v2.placas.json
"""

import argparse
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CORES = {"preto": "#000000", "vermelho translucido": "#E02020"}
AJUSTE = "Metadata/project_settings.config"
OBJETOS = "Metadata/model_settings.config"


class ErroFilamento(Exception):
    pass


def ajustar(dados_config, cor):
    """Devolve o JSON de configuração com a cor do filamento; recusa cor desconhecida ou JSON inválido."""
    if cor not in CORES:
        raise ErroFilamento(f"cor sem valor definido: {cor!r} (cores conhecidas: {', '.join(CORES)})")
    try:
        cfg = json.loads(dados_config)
    except json.JSONDecodeError as erro:
        raise ErroFilamento(f"project_settings.config ilegível: {erro}") from erro
    n = len(cfg.get("filament_colour", ["x"]))
    cfg["filament_colour"] = [CORES[cor]] * n
    cfg["filament_multi_colour"] = [CORES[cor]] * n
    cfg["filament_notes"] = f"Cor prevista: {cor}. Perfil do filamento a confirmar com o carretel usado."
    return json.dumps(cfg, ensure_ascii=False, indent=4)


def objetos_fora_do_filamento_1(xml):
    return [e for e in re.findall(r'<metadata key="extruder" value="(\d+)"', xml) if e != "1"]


def processar(projeto, cor):
    projeto = Path(projeto)
    if not projeto.is_file():
        raise ErroFilamento(f"projeto não encontrado: {projeto}; monte as placas antes")
    with zipfile.ZipFile(projeto) as z:
        nomes = z.namelist()
        if AJUSTE not in nomes or OBJETOS not in nomes:
            raise ErroFilamento(f"{projeto.name} não é um projeto salvo pelo Bambu Studio (faltam arquivos de configuração)")
        fora = objetos_fora_do_filamento_1(z.read(OBJETOS).decode("utf-8"))
        if fora:
            raise ErroFilamento(f"{projeto.name}: objetos com filamento diferente de 1 ({fora}); uma cor por projeto")
        novo = ajustar(z.read(AJUSTE), cor)
        conteudo = {n: z.read(n) for n in nomes}
    conteudo[AJUSTE] = novo.encode("utf-8")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".3mf", dir=projeto.parent) as tmp:
        caminho_tmp = Path(tmp.name)
    try:
        with zipfile.ZipFile(caminho_tmp, "w", zipfile.ZIP_DEFLATED) as z:
            for nome in nomes:
                z.writestr(nome, conteudo[nome])
        shutil.move(str(caminho_tmp), projeto)
    finally:
        caminho_tmp.unlink(missing_ok=True)


def principal(argv=None):
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("plano")
    p.add_argument("--pasta", default=str(RAIZ / "stl" / "placas"))
    a = p.parse_args(argv)
    try:
        plano = json.loads(Path(a.plano).read_text(encoding="utf-8"))
        for placa in plano["placas"]:
            processar(Path(a.pasta) / f"{placa['nome']}.3mf", placa["cor"])
            print(f"{placa['nome']}: filamento {placa['cor']} ({CORES[placa['cor']]})")
    except (OSError, json.JSONDecodeError, KeyError, zipfile.BadZipFile, ErroFilamento) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(principal())
