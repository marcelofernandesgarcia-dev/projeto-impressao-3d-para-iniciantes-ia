"""Leitura de STL binário e cálculo de volume.

Funções puras (exceto a leitura do arquivo). O volume vem da soma dos volumes assinados dos
tetraedros formados por cada triângulo e a origem; vale para malhas fechadas e bem orientadas.
"""

import math
import struct

TAMANHO_CABECALHO = 80
TAMANHO_TRIANGULO = 50  # 12 floats (normal + 3 vértices) + 2 bytes de atributo


class ErroMalha(ValueError):
    """STL ilegível, truncado ou em formato não suportado."""


def volume_de_triangulos(triangulos):
    """Volume (mm3) de uma malha fechada; cada triângulo é ((x,y,z), (x,y,z), (x,y,z))."""
    total = 0.0
    for (ax, ay, az), (bx, by, bz), (cx, cy, cz) in triangulos:
        total += (ax * (by * cz - bz * cy) - ay * (bx * cz - bz * cx) + az * (bx * cy - by * cx)) / 6.0
    return abs(total)


def area_em_balanco(triangulos, angulo_max_graus, z_base=0.0, tolerancia_z=0.01):
    """Área (mm2) das faces voltadas para baixo mais inclinadas que o balanço máximo.

    Ângulo medido a partir da vertical: face vertical = 0 graus; face horizontal virada para baixo
    = 90 graus. Faces apoiadas na mesa (todos os vértices em z <= z_base + tolerancia_z) não contam.
    Exige normais orientadas para fora (o que o OpenSCAD e o Bambu Studio produzem).
    Não distingue pontes curtas (que costumam imprimir sem suporte): reporta toda face horizontal
    suspensa, deixando a decisão para quem lê o resultado.
    """
    if not 0 < angulo_max_graus < 90:
        raise ErroMalha(f"balanço máximo deve estar entre 0 e 90 graus, recebido {angulo_max_graus}")
    limite = -math.sin(math.radians(angulo_max_graus)) - 1e-3   # folga para erro de ponto flutuante
    total = 0.0
    for (ax, ay, az), (bx, by, bz), (cx, cy, cz) in triangulos:
        ux, uy, uz = bx - ax, by - ay, bz - az
        vx, vy, vz = cx - ax, cy - ay, cz - az
        nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        norma = math.sqrt(nx * nx + ny * ny + nz * nz)
        if norma == 0.0:
            continue                                          # triângulo degenerado
        if nz / norma < limite and max(az, bz, cz) > z_base + tolerancia_z:
            total += norma / 2.0
    return total


def ler_stl_binario(caminho):
    """Lê um STL binário e devolve a lista de triângulos. Rejeita arquivo truncado ou ASCII."""
    try:
        with open(caminho, "rb") as arquivo:
            dados = arquivo.read()
    except FileNotFoundError as erro:
        raise ErroMalha(f"arquivo não encontrado: {caminho}") from erro
    if len(dados) < TAMANHO_CABECALHO + 4:
        raise ErroMalha(f"STL muito curto: {caminho}")
    (quantidade,) = struct.unpack_from("<I", dados, TAMANHO_CABECALHO)
    esperado = TAMANHO_CABECALHO + 4 + quantidade * TAMANHO_TRIANGULO
    if len(dados) != esperado:
        raise ErroMalha(
            f"STL não é binário válido (tamanho {len(dados)} B, esperado {esperado} B para {quantidade} triângulos); "
            "exporte com --export-format binstl")
    triangulos = []
    deslocamento = TAMANHO_CABECALHO + 4
    for _ in range(quantidade):
        v = struct.unpack_from("<12f", dados, deslocamento)
        triangulos.append(((v[3], v[4], v[5]), (v[6], v[7], v[8]), (v[9], v[10], v[11])))
        deslocamento += TAMANHO_TRIANGULO
    return triangulos


def volume_do_stl(caminho):
    """Volume (mm3) de um STL binário."""
    return volume_de_triangulos(ler_stl_binario(caminho))
