"""Regras de verificação do ciclo de modelagem 3D.

Funções puras: não dependem do OpenSCAD, do disco nem de framework. Todos os limites
chegam por parâmetro (vêm de config/projeto.json), nunca como número fixo aqui.
"""

from dataclasses import dataclass


class ErroConfiguracao(ValueError):
    """Configuração ausente ou inválida."""


@dataclass(frozen=True)
class Resultado:
    ok: bool
    mensagem: str


def validar_configuracao(cfg):
    """Confere a estrutura mínima de config/projeto.json e devolve o próprio dicionário."""
    try:
        volume = cfg["impressora"]["volume_mm"]
        parede = cfg["regras"]["parede_minima_mm"]
        tolerancia = cfg["regras"]["tolerancia_mm"]
        cfg["openscad"]["executavel"]
        cfg["openscad"]["motor_padrao"]
    except (KeyError, TypeError) as erro:
        raise ErroConfiguracao(f"configuração incompleta: falta {erro}") from erro
    if len(volume) != 3 or any(v <= 0 for v in volume):
        raise ErroConfiguracao("volume_mm deve ter 3 valores positivos")
    if parede <= 0 or tolerancia < 0:
        raise ErroConfiguracao("parede_minima_mm deve ser positiva e tolerancia_mm não negativa")
    if cfg["openscad"]["motor_padrao"] not in ("manifold", "cgal"):
        raise ErroConfiguracao("motor_padrao deve ser 'manifold' ou 'cgal'")
    return cfg


def cabe_no_volume(dimensoes, volume):
    """A peça (x, y, z) cabe no volume de impressão? Igualdade ao limite é aceita."""
    if len(dimensoes) != 3 or any(d is None or d < 0 for d in dimensoes):
        return Resultado(False, f"dimensões inválidas: {dimensoes}")
    excedidas = [
        f"{eixo}={d:g} > {limite:g}"
        for eixo, d, limite in zip("XYZ", dimensoes, volume)
        if d > limite
    ]
    if excedidas:
        return Resultado(False, "excede o volume de impressão: " + ", ".join(excedidas))
    return Resultado(True, "cabe no volume de impressão")


def parede_valida(parede_mm, minima_mm):
    """A parede restante atende ao mínimo adotado? Igualdade é aceita."""
    if parede_mm is None or parede_mm < 0:
        return Resultado(False, f"parede inválida: {parede_mm}")
    if parede_mm < minima_mm:
        return Resultado(False, f"parede de {parede_mm:g} mm abaixo do mínimo de {minima_mm:g} mm")
    return Resultado(True, "parede dentro do mínimo")


def dimensoes_conferem(medidas, esperadas, tolerancia):
    """Compara medidas com esperadas; um valor esperado None não é verificado."""
    if len(medidas) != 3 or len(esperadas) != 3:
        return Resultado(False, "medidas e esperadas precisam ter 3 valores")
    if tolerancia < 0:
        return Resultado(False, "tolerância não pode ser negativa")
    divergentes = [
        f"{eixo}: medido {m:g}, esperado {e:g}"
        for eixo, m, e in zip("XYZ", medidas, esperadas)
        if e is not None and abs(m - e) > tolerancia
    ]
    if divergentes:
        return Resultado(False, "medidas divergem do esperado (" + "; ".join(divergentes) + ")")
    return Resultado(True, "medidas conferem")


def motores_equivalentes(dim_a, dim_b, tolerancia):
    """Dois motores devem gerar a mesma caixa envolvente dentro da tolerância."""
    return dimensoes_conferem(dim_a, dim_b, tolerancia)
