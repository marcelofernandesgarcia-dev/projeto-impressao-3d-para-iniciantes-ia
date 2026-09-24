"""Leitura dos dados de fatiamento (tempo e filamento) de um .3mf gerado pelo Bambu Studio.

Só o .3mf **fatiado** traz esses dados em Metadata/slice_info.config. O .3mf de projeto salvo com
Ctrl+S contém apenas o cabeçalho. O arquivo é local e produzido pelo próprio fatiador; ainda assim,
qualquer falha de leitura vira ErroFatiamento com mensagem clara.

Verificado com Bambu Studio 02.08.04.57 em 24/09/2026.
"""

import xml.etree.ElementTree as ET
import zipfile

CAMINHO_INTERNO = "Metadata/slice_info.config"


class ErroFatiamento(ValueError):
    """O arquivo não pôde ser lido ou não contém dados de fatiamento."""


def _numero(texto, campo):
    try:
        return float(texto)
    except (TypeError, ValueError) as erro:
        raise ErroFatiamento(f"valor inválido em '{campo}': {texto!r}") from erro


def interpretar_slice_info(xml_texto):
    """Extrai os dados da primeira placa a partir do texto XML de slice_info.config."""
    try:
        raiz = ET.fromstring(xml_texto)
    except ET.ParseError as erro:
        raise ErroFatiamento(f"slice_info.config ilegível: {erro}") from erro

    placa = raiz.find("plate")
    if placa is None:
        raise ErroFatiamento("o arquivo não foi fatiado (não há dados da placa); exporte o .3mf fatiado ou fatie pela linha de comando")
    meta = {m.get("key"): m.get("value") for m in placa.findall("metadata")}
    for obrigatorio in ("prediction", "weight"):
        if obrigatorio not in meta:
            raise ErroFatiamento(f"campo obrigatório ausente: {obrigatorio}")

    tempo_s = _numero(meta["prediction"], "prediction")
    peso_g = _numero(meta["weight"], "weight")
    if tempo_s <= 0:
        raise ErroFatiamento(f"tempo estimado inválido: {tempo_s:g} s")
    if peso_g < 0:
        raise ErroFatiamento(f"peso inválido: {peso_g:g} g")

    filamentos = [
        {
            "material": f.get("type"),
            "comprimento_m": _numero(f.get("used_m"), "used_m"),
            "peso_g": _numero(f.get("used_g"), "used_g"),
        }
        for f in placa.findall("filament")
    ]
    return {
        "tempo_total_s": tempo_s,
        "peso_total_g": peso_g,
        "filamentos": filamentos,
        "bico_mm": _numero(meta["nozzle_diameters"], "nozzle_diameters") if "nozzle_diameters" in meta else None,
        "usa_suporte": meta.get("support_used") == "true",
    }


def ler_3mf_fatiado(caminho):
    """Lê tempo e filamento de um .3mf fatiado. Levanta ErroFatiamento em qualquer falha."""
    try:
        with zipfile.ZipFile(caminho) as pacote:
            if CAMINHO_INTERNO not in pacote.namelist():
                raise ErroFatiamento(f"{CAMINHO_INTERNO} não encontrado; não parece um .3mf do Bambu Studio")
            texto = pacote.read(CAMINHO_INTERNO).decode("utf-8", errors="replace")
    except FileNotFoundError as erro:
        raise ErroFatiamento(f"arquivo não encontrado: {caminho}") from erro
    except zipfile.BadZipFile as erro:
        raise ErroFatiamento(f"arquivo corrompido ou não é um .3mf: {caminho}") from erro
    return interpretar_slice_info(texto)
