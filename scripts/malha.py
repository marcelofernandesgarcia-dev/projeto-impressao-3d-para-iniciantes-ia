"""Leitura, análise e escala de malhas STL.

Funções puras (exceto a leitura e a gravação de arquivo), só biblioteca padrão. O volume vem da soma
dos volumes assinados dos tetraedros formados por cada triângulo e a origem; vale para malhas
fechadas e bem orientadas.
"""

import math
import re
import struct

TAMANHO_CABECALHO = 80
TAMANHO_TRIANGULO = 50  # 12 floats (normal + 3 vértices) + 2 bytes de atributo
CASAS_SOLDAGEM = 5      # vértices iguais até 1e-5 mm são o mesmo ponto


class ErroMalha(ValueError):
    """STL ilegível, truncado ou em formato não suportado."""


# ---------- Volume e balanço ----------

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


# ---------- Estabilidade em pé ----------

def centro_de_massa(triangulos):
    """Centroide do sólido (densidade uniforme), pela soma dos tetraedros com a origem. Malha fechada."""
    total = cx = cy = cz = 0.0
    for (ax, ay, az), (bx, by, bz), (ex, ey, ez) in triangulos:
        v = (ax * (by * ez - bz * ey) - ay * (bx * ez - bz * ex) + az * (bx * ey - by * ex)) / 6.0
        total += v
        cx += v * (ax + bx + ex) / 4.0
        cy += v * (ay + by + ey) / 4.0
        cz += v * (az + bz + ez) / 4.0
    if abs(total) < 1e-9:
        raise ErroMalha("volume nulo: não há como calcular o centro de massa")
    return (cx / total, cy / total, cz / total)


def envoltoria_convexa(pontos):
    """Envoltória convexa 2D (cadeia monótona), em sentido anti-horário, sem pontos colineares."""
    unicos = sorted(set(pontos))
    if len(unicos) <= 2:
        return unicos

    def giro(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    baixo, cima = [], []
    for p in unicos:
        while len(baixo) >= 2 and giro(baixo[-2], baixo[-1], p) <= 0:
            baixo.pop()
        baixo.append(p)
    for p in reversed(unicos):
        while len(cima) >= 2 and giro(cima[-2], cima[-1], p) <= 0:
            cima.pop()
        cima.append(p)
    return baixo[:-1] + cima[:-1]


def estabilidade_em_pe(triangulos, tolerancia_z=0.05):
    """Estabilidade de uma peça apoiada nos pontos mais baixos (a peça deve estar modelada em pé).

    Devolve o centro de massa, a altura dele acima do apoio, a margem (menor distância do centro de
    massa, projetado na mesa, até a borda da base de apoio; negativa se cair fora) e o ângulo de
    tombamento = atan(margem / altura do centro de massa). Ângulo <= 0 significa que tomba sozinha.
    A base de apoio é a envoltória convexa dos vértices em z <= z mínimo + tolerância.
    """
    (_, _, z0), _ = caixa_envolvente(triangulos)
    apoio = {(x, y) for tri in triangulos for (x, y, z) in tri if z <= z0 + tolerancia_z}
    casco = envoltoria_convexa(list(apoio))
    cx, cy, cz = centro_de_massa(triangulos)
    altura = cz - z0
    if altura <= 0:
        raise ErroMalha("centro de massa não está acima do apoio: malha invertida ou aberta")
    if len(casco) < 3:
        margem = 0.0            # apoio em ponto ou linha: não segura a peça em pé
    else:
        margem = min(
            ((b[0] - a[0]) * (cy - a[1]) - (b[1] - a[1]) * (cx - a[0])) / math.hypot(b[0] - a[0], b[1] - a[1])
            for a, b in zip(casco, casco[1:] + casco[:1]))
    return {
        "centro_de_massa": (cx, cy, cz),
        "altura_cm_mm": altura,
        "pontos_de_apoio": len(apoio),
        "margem_mm": margem,
        "angulo_tombamento_graus": math.degrees(math.atan2(margem, altura)),
    }


# ---------- Topologia ----------

def analisar_topologia(triangulos):
    """Conta arestas abertas, arestas compartilhadas por mais de 2 triângulos e peças separadas.

    Uma malha fechada (imprimível) tem 0 arestas abertas e 0 não-manifold. Vértices são soldados
    por arredondamento (CASAS_SOLDAGEM casas), então STL com vértices duplicados também é analisado
    corretamente. Triângulos que degeneram após a soldagem são ignorados.
    """
    indice = {}
    pai = []

    def achar(x):
        while pai[x] != x:
            pai[x] = pai[pai[x]]
            x = pai[x]
        return x

    arestas = {}
    usados = set()
    validos = 0
    for tri in triangulos:
        ids = []
        for (x, y, z) in tri:
            chave = (round(x, CASAS_SOLDAGEM), round(y, CASAS_SOLDAGEM), round(z, CASAS_SOLDAGEM))
            i = indice.get(chave)
            if i is None:
                i = len(pai)
                indice[chave] = i
                pai.append(i)
            ids.append(i)
        if len(set(ids)) < 3:
            continue
        validos += 1
        usados.update(ids)
        for a, b in ((0, 1), (1, 2), (2, 0)):
            ra, rb = achar(ids[a]), achar(ids[b])
            if ra != rb:
                pai[ra] = rb
            par = (ids[a], ids[b]) if ids[a] < ids[b] else (ids[b], ids[a])
            arestas[par] = arestas.get(par, 0) + 1
    return {
        "triangulos_validos": validos,
        "arestas_abertas": sum(1 for c in arestas.values() if c == 1),
        "arestas_nao_manifold": sum(1 for c in arestas.values() if c > 2),
        "componentes": len({achar(i) for i in usados}),
    }


# ---------- Medidas e escala ----------

def caixa_envolvente(triangulos):
    """((minx, miny, minz), (maxx, maxy, maxz)) da malha. Malha vazia levanta ErroMalha."""
    xs, ys, zs = [], [], []
    for tri in triangulos:
        for (x, y, z) in tri:
            xs.append(x)
            ys.append(y)
            zs.append(z)
    if not xs:
        raise ErroMalha("malha vazia: não há triângulos")
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


def dimensoes(triangulos):
    (x0, y0, z0), (x1, y1, z1) = caixa_envolvente(triangulos)
    return [x1 - x0, y1 - y0, z1 - z0]


def fator_de_escala(dimensoes_mm, eixo, medida_real_mm):
    """Fator uniforme que leva a dimensão `eixo` ('x', 'y' ou 'z') à medida real informada."""
    indices = {"x": 0, "y": 1, "z": 2}
    if eixo not in indices:
        raise ErroMalha(f"eixo inválido: {eixo!r} (use x, y ou z)")
    if medida_real_mm is None or medida_real_mm <= 0:
        raise ErroMalha(f"medida real deve ser positiva, recebido {medida_real_mm}")
    atual = dimensoes_mm[indices[eixo]]
    if atual <= 0:
        raise ErroMalha(f"a malha não tem extensão no eixo {eixo}")
    return medida_real_mm / atual


def escalar(triangulos, fator):
    """Escala uniforme em torno da origem."""
    if fator <= 0:
        raise ErroMalha(f"fator de escala deve ser positivo, recebido {fator}")
    return [tuple((x * fator, y * fator, z * fator) for (x, y, z) in tri) for tri in triangulos]


def assentar_na_mesa(triangulos):
    """Translada a malha para que o ponto mais baixo fique em z = 0."""
    (_, _, z0), _ = caixa_envolvente(triangulos)
    return [tuple((x, y, z - z0) for (x, y, z) in tri) for tri in triangulos]


def unidade_suspeita(dimensoes_mm, minimo_plausivel_mm, maximo_plausivel_mm):
    """Mensagem se a maior dimensão sugere unidade errada (metros, polegadas, escala normalizada)."""
    if minimo_plausivel_mm <= 0 or maximo_plausivel_mm <= minimo_plausivel_mm:
        raise ErroMalha("limites de plausibilidade inválidos")
    maior = max(dimensoes_mm)
    if maior < minimo_plausivel_mm:
        return (f"maior dimensão de {maior:g} mm é menor que {minimo_plausivel_mm:g} mm: o modelo provavelmente está em "
                "metros, polegadas ou escala normalizada; informe uma medida real para reescalar")
    if maior > maximo_plausivel_mm:
        return (f"maior dimensão de {maior:g} mm é maior que {maximo_plausivel_mm:g} mm: unidade ou escala provavelmente errada")
    return None


# ---------- Leitura e gravação de STL ----------

def _triangulos_de_binario(dados, origem):
    if len(dados) < TAMANHO_CABECALHO + 4:
        raise ErroMalha(f"STL muito curto: {origem}")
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


def _ler_bytes(caminho):
    try:
        with open(caminho, "rb") as arquivo:
            return arquivo.read()
    except FileNotFoundError as erro:
        raise ErroMalha(f"arquivo não encontrado: {caminho}") from erro


def ler_stl_binario(caminho):
    """Lê um STL binário e devolve a lista de triângulos. Rejeita arquivo truncado ou ASCII."""
    return _triangulos_de_binario(_ler_bytes(caminho), caminho)


_PADRAO_VERTICE = re.compile(rb"vertex\s+(\S+)\s+(\S+)\s+(\S+)")


def ler_stl(caminho):
    """Lê STL binário ou ASCII (serviços de terceiros costumam exportar ASCII)."""
    dados = _ler_bytes(caminho)
    if len(dados) >= TAMANHO_CABECALHO + 4:
        (quantidade,) = struct.unpack_from("<I", dados, TAMANHO_CABECALHO)
        if len(dados) == TAMANHO_CABECALHO + 4 + quantidade * TAMANHO_TRIANGULO:
            return _triangulos_de_binario(dados, caminho)
    vertices = _PADRAO_VERTICE.findall(dados)
    if not vertices or len(vertices) % 3 != 0:
        raise ErroMalha(f"não foi possível ler {caminho} como STL binário nem ASCII")
    try:
        numeros = [(float(a), float(b), float(c)) for a, b, c in vertices]
    except ValueError as erro:
        raise ErroMalha(f"número inválido em STL ASCII: {caminho}") from erro
    return [tuple(numeros[i:i + 3]) for i in range(0, len(numeros), 3)]


def gravar_stl_binario(triangulos, caminho):
    """Grava um STL binário (normais zeradas; os fatiadores recalculam)."""
    with open(caminho, "wb") as arquivo:
        arquivo.write(b"\0" * TAMANHO_CABECALHO)
        arquivo.write(struct.pack("<I", len(triangulos)))
        for a, b, c in triangulos:
            arquivo.write(struct.pack("<12fH", 0, 0, 0, *a, *b, *c, 0))


def volume_do_stl(caminho):
    """Volume (mm3) de um STL binário."""
    return volume_de_triangulos(ler_stl_binario(caminho))
