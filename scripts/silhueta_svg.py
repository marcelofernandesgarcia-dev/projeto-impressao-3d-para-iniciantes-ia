"""Gera as camadas SVG (em mm) do chaveiro do robozinho a partir da imagem de referência.

Uso:
    python scripts/silhueta_svg.py --imagem <png> --saida assets/svg --previa <png de conferência>

O contorno vem do recorte automático (GrabCut, OpenCV) da imagem; as regiões de relevo (viseira, olhos, barba, gravata,
fones, pneus) são polígonos e elipses marcados à mão sobre a imagem. TODAS as proporções são ESTIMATIVAS SEM ESCALA,
tiradas da imagem, e devem ser confirmadas pelo autor. Nenhum dado sai do computador.

Camadas (cada uma cobre o mesmo enquadramento; a de cima está contida na de baixo, para não haver balanço):
    camada_1  silhueta inteira (base)
    camada_2  tudo, exceto a viseira (a viseira fica rebaixada); olhos e sorriso sobem de volta
    camada_3  barba, gravata, fones e pneus
Somente biblioteca do OpenCV, NumPy e Pillow já instaladas.
"""

import argparse
import json
import logging
import sys
import uuid
from pathlib import Path

import cv2
import numpy as np

log = logging.getLogger("silhueta_svg")

# Parâmetros de projeto (mm). Provisórios até haver peça impressa.
ALTURA_TOTAL_MM = 50.0        # altura pedida pelo usuário, com a argola
ARGOLA_DIAM_EXT_MM = 10.0
ARGOLA_DIAM_FURO_MM = 5.0
ARGOLA_ACIMA_MM = 3.5         # centro do furo acima do topo da cabeça
PAREDE_MIN_MM = 1.2           # mesma regra de config/projeto.json
MARGEM_MM = 1.5
LARGURA_LINHA_MM = 0.8        # largura mínima de uma linha vazada (2 filetes de 0,4 mm de bico, provisório)
AREA_MIN_LINHA_MM2 = 1.0      # linhas com menos área que isto são descartadas
AREA_MIN_PECA_MM2 = 1.5       # peças brancas menores que isto são descartadas (o preto do fundo aparece no lugar)

# Recorte do robô na imagem original (x, y, largura, altura em pixels): exclui balões, ícones e plataforma.
RETANGULO_ROBO = (178, 78, 315, 262)

# Marcações à mão, em coordenadas da imagem ampliada 3x recortada em (160, 60): (X, Y) -> pixel (160 + X/3, 60 + Y/3).
VISEIRA = [(345, 200), (365, 165), (420, 152), (610, 152), (665, 165), (690, 200), (700, 300), (690, 345),
           (335, 345), (335, 300)]
OLHOS = [((410, 262), 24), ((612, 262), 24)]           # (centro, raio)
SORRISO = [(478, 285), (498, 300), (525, 300), (545, 285)]  # linha, engrossada até a parede mínima
BARBA = [(283, 330), (290, 400), (330, 470), (400, 510), (470, 538), (520, 542), (580, 525), (650, 495), (715, 450),
         (760, 405), (772, 360), (745, 325), (700, 345), (650, 372), (560, 335), (500, 320), (440, 335), (370, 362),
         (330, 345)]
GRAVATA = [(430, 525), (488, 545), (525, 545), (580, 525), (580, 572), (525, 555), (490, 555), (430, 572)]
FONES = [((783, 292), (40, 78)), ((272, 275), (24, 62))]      # (centro, semieixos)
PNEUS = [((315, 745), (52, 62)), ((700, 752), (52, 66))]

# Linhas pretas vazadas (coordenadas da imagem 3x, como as regiões acima): (pontos, fechado).
LINHAS_MAO = [
    ([(397, 612), (397, 690), (430, 720), (620, 720), (655, 690), (655, 612)], False),                            # painel do peito (aberto em cima, sob a gravata)
    ([(148, 575), (178, 588), (210, 565), (216, 532)], False),                                                     # punho esquerdo
    ([(828, 522), (862, 548), (905, 548), (915, 520)], False),                                                     # punho direito
]
FONES_LINHA = [((783, 292), (28, 58))]                                            # anel dentro do fone da direita (o da esquerda fica escondido)
PNEUS_LINHA = [((315, 745), (42, 52), (12, 16)), ((700, 752), (42, 56), (12, 17))]  # (centro, anel, cubo)


def z(ponto):
    return 160 + ponto[0] / 3.0, 60 + ponto[1] / 3.0


def recortar(im):
    massa = np.zeros(im.shape[:2], np.uint8)
    fundo = np.zeros((1, 65), np.float64)
    frente = np.zeros((1, 65), np.float64)
    cv2.grabCut(im, massa, RETANGULO_ROBO, fundo, frente, 8, cv2.GC_INIT_WITH_RECT)
    m = np.where((massa == 1) | (massa == 3), 255, 0).astype(np.uint8)
    contornos, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contornos:
        raise ValueError("recorte vazio: a imagem não tem o robô na área esperada")
    maior = max(contornos, key=cv2.contourArea)
    sil = np.zeros_like(m)
    cv2.drawContours(sil, [maior], -1, 255, -1)
    return sil, cv2.boundingRect(maior)


def poligono(forma, pontos, cor=255):
    cv2.fillPoly(forma, [np.array([z(p) for p in pontos], np.float64).round().astype(np.int32)], cor)


def elipse(forma, centro, eixos, cor=255):
    cx, cy = z(centro)
    cv2.ellipse(forma, (int(round(cx)), int(round(cy))), (int(round(eixos[0] / 3)), int(round(eixos[1] / 3))), 0, 0, 360, cor, -1)


def regioes(forma_img):
    """Máscaras (pixels da imagem) de cada região marcada à mão."""
    alto, largo = forma_img
    novo = lambda: np.zeros((alto, largo), np.uint8)
    viseira, olhos, barba, gravata, fones, pneus = novo(), novo(), novo(), novo(), novo(), novo()
    poligono(viseira, VISEIRA)
    for centro, raio in OLHOS:
        elipse(olhos, centro, (raio, raio))
    cv2.polylines(olhos, [np.array([z(p) for p in SORRISO]).round().astype(np.int32)], False, 255, 3)
    poligono(barba, BARBA)
    poligono(gravata, GRAVATA)
    for centro, eixos in FONES:
        elipse(fones, centro, eixos)
    for centro, eixos in PNEUS:
        elipse(pneus, centro, eixos)
    return viseira, olhos, barba, gravata, fones, pneus


def gerar(imagem, saida, previa, argola_acima=ARGOLA_ACIMA_MM, prefixo="chaveiro_robozinho", reserva_inferior=0.0, placa=None, linhas=False):
    """placa: None (chaveiro solto) ou dict com quadro_mm=(largura, altura), largura_robo_mm, centro_x_mm e base_y_mm (y para baixo):
    o robô é reduzido para essa largura e apoiado nessa linha, dentro de um enquadramento do tamanho da placa."""
    # imdecode: o cv2.imread não abre caminhos com acento no Windows (o cofre tem acentos).
    im = cv2.imdecode(np.fromfile(str(imagem), np.uint8), cv2.IMREAD_COLOR) if Path(imagem).is_file() else None
    if im is None:
        raise FileNotFoundError(f"imagem ilegível ou inexistente: {imagem}")
    sil, (bx, by, bw, bh) = recortar(im)
    viseira, olhos, barba, gravata, fones, pneus = regioes(im.shape[:2])

    fator = 36                                       # pixels por mm da grade fina
    if placa is None:
        # Escala: do topo da cabeça ao fundo do robô cabe a altura total menos a parte da argola acima da cabeça.
        topo_da_argola_mm = argola_acima + ARGOLA_DIAM_EXT_MM / 2   # do topo da cabeça ao topo da argola
        altura_robo_mm = ALTURA_TOTAL_MM - topo_da_argola_mm - reserva_inferior   # reserva: borda de outra peça sob o robô
        escala = altura_robo_mm / bh                     # mm por pixel da imagem
        largura_mm = bw * escala + 2 * MARGEM_MM
        altura_mm = ALTURA_TOTAL_MM + MARGEM_MM                     # o enquadramento tem folga embaixo; a peça mede ALTURA_TOTAL_MM
        desloc_x = (-bx * escala + MARGEM_MM) * fator
        deslocamento_y = topo_da_argola_mm * fator
        desloc_y = (-by * escala) * fator + deslocamento_y
    else:
        largura_mm, altura_mm = placa["quadro_mm"]
        escala = placa["largura_robo_mm"] / bw
        altura_robo_mm = bh * escala
        desloc_x = (placa["centro_x_mm"] - (bx + bw / 2) * escala) * fator
        desloc_y = (placa["base_y_mm"] - (by + bh) * escala) * fator
        deslocamento_y = desloc_y + by * escala * fator     # topo do robô, em pixels da grade fina
        topo_da_argola_mm = deslocamento_y / fator
    nl, na = int(round(largura_mm * fator)), int(round(altura_mm * fator))
    a = escala * fator
    matriz = np.float32([[a, 0, desloc_x],
                         [0, a, desloc_y]])

    def fina(mascara):
        return (cv2.warpAffine(mascara, matriz, (nl, na), flags=cv2.INTER_CUBIC) > 127).astype(np.uint8) * 255

    def disco(raio_mm):
        r = max(1, int(round(raio_mm * fator)))
        return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))

    base = fina(sil)
    # Fecha fendas menores que 0,8 mm e engrossa o que ficou mais fino que a parede mínima (antenas, dedos).
    base = cv2.morphologyEx(base, cv2.MORPH_CLOSE, disco(0.4))
    aberta = cv2.morphologyEx(base, cv2.MORPH_OPEN, disco(PAREDE_MIN_MM / 2))
    fino = cv2.subtract(base, aberta)
    # Só partes realmente finas (antenas, dedos) contam: rebarbas de canto somem com a erosão de 0,15 mm.
    fino = cv2.erode(fino, disco(0.15))
    base = cv2.bitwise_or(base, cv2.dilate(fino, disco(PAREDE_MIN_MM / 2 + 0.15)))

    def suavizar(m):
        borrada = cv2.GaussianBlur(m, (0, 0), 0.25 * fator)
        return (borrada > 127).astype(np.uint8) * 255

    base = suavizar(base)

    def dentro(m):
        return cv2.bitwise_and(fina(m), base)

    v = fina(viseira)
    olhos_f = dentro(olhos)
    # o sorriso é linha: engrossa até a parede mínima antes de recortar
    olhos_f = cv2.morphologyEx(olhos_f, cv2.MORPH_CLOSE, disco(0.3))
    camada3 = np.maximum.reduce([dentro(barba), dentro(gravata), dentro(fones), dentro(pneus)])
    camada3 = cv2.morphologyEx(camada3, cv2.MORPH_OPEN, disco(0.3))
    camada2 = cv2.bitwise_and(base, cv2.bitwise_not(v))
    camada2 = cv2.bitwise_or(camada2, olhos_f)
    camada2 = cv2.bitwise_or(camada2, camada3)
    camada2 = cv2.bitwise_and(camada2, base)
    camada2 = cv2.bitwise_and(suavizar(camada2), base)
    camada3 = cv2.bitwise_and(suavizar(camada3), camada2)

    # Regiões para a versão de duas cores (preto e branco): tudo recortado pela silhueta.
    preto_visor = cv2.bitwise_and(suavizar(fina(viseira)), base)
    pneus_f = suavizar(dentro(pneus))
    barba_f = suavizar(dentro(barba))
    # Figura branca (versão de duas cores): silhueta sem viseira e sem pneus (o corte dos pneus cresce 0,9 mm para não
    # deixar lascas), barba de volta por cima da viseira, olhos e sorriso. Abertura de 0,5 mm e filtro de área tiram lascas.
    cortes = cv2.bitwise_or(preto_visor, cv2.dilate(pneus_f, disco(0.9)))
    if linhas:      # com linhas: o pneu fica branco, contornado por um anel preto e com um cubo preto no centro
        cortes = preto_visor
    branco = cv2.bitwise_and(base, cv2.bitwise_not(cortes))
    branco = cv2.bitwise_or(branco, barba_f)
    linhas_f = np.zeros_like(branco)
    if linhas:
        # Linhas pretas vazadas, marcadas à mão sobre a imagem (a extração automática dos contornos da ilustração ficou
        # ruidosa: manchas no peito, restos do texto CHATBOT). Cada traço é desenhado na grade fina, com LARGURA_LINHA_MM.
        def tracar(pontos, fechado=False):
            pts = np.array([matriz @ np.array([*z(p), 1.0]) for p in pontos], np.float64)
            cv2.polylines(linhas_f, [pts.round().astype(np.int32)], fechado, 255, int(round(LARGURA_LINHA_MM * fator)), cv2.LINE_AA)

        def elipse_pontos(centro, eixos, n=48):
            return [(centro[0] + eixos[0] * np.cos(t), centro[1] + eixos[1] * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]

        for tracado, fechado in LINHAS_MAO:
            tracar(tracado, fechado)
        for centro, eixos in FONES_LINHA:
            tracar(elipse_pontos(centro, eixos), True)
        for centro, eixos, cubo in PNEUS_LINHA:
            tracar(elipse_pontos(centro, eixos), True)
            cx, cy = (matriz @ np.array([*z(centro), 1.0])).round().astype(int)
            cv2.ellipse(linhas_f, (int(cx), int(cy)), (int(cubo[0] / 3 * escala * fator), int(cubo[1] / 3 * escala * fator)), 0, 0, 360, 255, -1)
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
        h_, s_, v_ = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        laranja = (((h_ >= 8) & (h_ <= 28) & (s_ >= 150) & (v_ >= 170)).astype(np.uint8)) * 255
        gravata_px = np.zeros_like(laranja)
        poligono(gravata_px, GRAVATA)
        laranja = cv2.bitwise_and(laranja, gravata_px)
        gravata_f = cv2.morphologyEx(fina(laranja), cv2.MORPH_CLOSE, disco(0.5))
        gravata_f = cv2.dilate(gravata_f, disco(0.3))
        linhas_f = cv2.bitwise_and(cv2.bitwise_or(linhas_f, gravata_f), base)
        nl_, rot_, est_, _ = cv2.connectedComponentsWithStats(linhas_f, connectivity=8)
        for i in range(1, nl_):
            if est_[i, cv2.CC_STAT_AREA] < AREA_MIN_LINHA_MM2 * fator * fator:
                linhas_f[rot_ == i] = 0
        linhas_f = suavizar(linhas_f)
        branco = cv2.bitwise_and(branco, cv2.bitwise_not(linhas_f))
    branco = cv2.morphologyEx(branco, cv2.MORPH_OPEN, disco(0.4 if linhas else 0.5))
    branco = cv2.bitwise_or(branco, olhos_f)
    n, rotulos, estat, _ = cv2.connectedComponentsWithStats(branco, connectivity=8)
    for i in range(1, n):
        if estat[i, cv2.CC_STAT_AREA] < AREA_MIN_PECA_MM2 * fator * fator:
            branco[rotulos == i] = 0
    pecas_brancas = int(sum(1 for i in range(1, n) if estat[i, cv2.CC_STAT_AREA] >= AREA_MIN_PECA_MM2 * fator * fator))
    camadas = {"camada_1": base, "camada_2": camada2, "camada_3": camada3,
               "visor": preto_visor, "pneus": pneus_f, "barba": barba_f, "olhos": olhos_f, "branco": branco}
    if linhas:
        camadas["linhas"] = linhas_f
    saida.mkdir(parents=True, exist_ok=True)
    for nome, m in camadas.items():
        (saida / f"{prefixo}_{nome}.svg").write_text(svg(m, fator, largura_mm, altura_mm), encoding="utf-8")

    centro_x = (bx + bw / 2 - bx) * escala + MARGEM_MM
    info = {
        "largura_mm": round(largura_mm, 2), "altura_mm": round(altura_mm, 2), "largura_da_peca_mm": round(bw * escala, 2), "altura_da_peca_mm": ALTURA_TOTAL_MM,
        "escala_mm_por_pixel": round(escala, 5), "argola_x_mm": round(centro_x, 2),
        "argola_y_mm": round(deslocamento_y / fator - argola_acima, 2),
        "topo_do_robo_y_mm": round(deslocamento_y / fator, 2) if placa else None,
        "altura_do_robo_mm": round(altura_robo_mm, 2), "pecas_brancas": pecas_brancas,
        "aviso": "proporções estimadas sem escala, tiradas da imagem",
    }
    (saida / f"{prefixo}_enquadramento.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")

    if previa:
        rgb = np.full((na, nl, 3), 255, np.uint8)
        rgb[base > 0] = (210, 210, 210)
        rgb[camada2 > 0] = (150, 150, 150)
        rgb[camada3 > 0] = (60, 60, 60)
        if placa is not None:      # modo placa: fundo preto, figura branca (como será impressa), linhas vazadas em vermelho
            rgb[:] = (20, 20, 20)
            rgb[branco > 0] = (245, 245, 245)
            rgb[linhas_f > 0] = (60, 60, 200)
        cv2.imwrite(str(previa), rgb)
    log.info("camadas geradas", extra={"contexto": info})
    return info


def svg(mascara, fator, largura_mm, altura_mm):
    """Máscara fina -> caminhos SVG em mm (buracos por evenodd)."""
    contornos, hierarquia = cv2.findContours(mascara, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    partes = []
    for c in contornos:
        c = cv2.approxPolyDP(c, 0.6, True)
        if len(c) < 3 or cv2.contourArea(c) < 4:
            continue
        pts = " L".join(f"{p[0][0] / fator:.3f},{p[0][1] / fator:.3f}" for p in c)
        partes.append(f"M{pts} Z")
    d = " ".join(partes)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{largura_mm:.3f}mm" height="{altura_mm:.3f}mm" '
            f'viewBox="0 0 {largura_mm:.3f} {altura_mm:.3f}">\n'
            f'  <!-- Contorno extraído da imagem de referência (uso pessoal; origem a confirmar). Proporções estimadas. -->\n'
            f'  <path d="{d}" fill="#000000" fill-rule="evenodd"/>\n</svg>\n')


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--imagem", required=True, type=Path)
    p.add_argument("--saida", required=True, type=Path)
    p.add_argument("--previa", type=Path)
    p.add_argument("--argola-acima", type=float, default=ARGOLA_ACIMA_MM, help="mm do furo da argola acima do topo da cabeça")
    p.add_argument("--prefixo", default="chaveiro_robozinho", help="prefixo dos arquivos gerados")
    p.add_argument("--placa", nargs=5, type=float, metavar=("QUADRO_L", "QUADRO_A", "LARGURA_ROBO", "CENTRO_X", "BASE_Y"),
                   help="modo placa: enquadramento (mm), largura do robô, centro x e linha de apoio y (para baixo)")
    p.add_argument("--linhas", action="store_true", help="recorta linhas pretas vazadas a partir dos contornos escuros da imagem")
    p.add_argument("--reserva-inferior", type=float, default=0.0, help="mm reservados sob o robô (borda de outra peça)")
    args = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO, stream=sys.stderr,
                        format='{"nivel":"%(levelname)s","mensagem":"%(message)s","correlacao":"' + uuid.uuid4().hex[:8] + '"}')
    try:
        placa = None if not args.placa else {"quadro_mm": (args.placa[0], args.placa[1]), "largura_robo_mm": args.placa[2],
                                              "centro_x_mm": args.placa[3], "base_y_mm": args.placa[4]}
        gerar(args.imagem, args.saida, args.previa, args.argola_acima, args.prefixo, args.reserva_inferior, placa, args.linhas)
    except (FileNotFoundError, ValueError, cv2.error) as erro:
        log.error("falha ao gerar as camadas: %s", erro)
        print(f"Não foi possível gerar as camadas: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
