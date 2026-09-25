"""Experimento de 24/09/2026 (não é ferramenta final; base da fase F3). Spike: retenção por varredura. Desloca a maquete do celular em cada direção, em passos de 1 mm,
e mede o volume de interseção com a peça (via OpenSCAD). Direção 'livre' = o celular sai sem bater.
Uso: python varredura.py [caminho do .scad] [parte da peça]"""
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(r"C:\Users\marce\Projetos\impressao-3d")
sys.path.insert(0, str(RAIZ / "scripts"))
import malha  # noqa: E402

OPENSCAD = r"C:\Program Files\OpenSCAD (Nightly)\openscad.com"
FONTE = RAIZ / "modelos" / "suporte_celular_moto.scad"
PASSO = 1.0
LIMITE = 30  # mm de deslocamento máximo testado
TOLERANCIA_MM3 = 1.0  # volume de interseção acima disto = bate

DIRECOES = {"+X": (1, 0, 0), "-X": (-1, 0, 0), "+Y": (0, 1, 0), "-Y": (0, -1, 0), "+Z": (0, 0, 1), "-Z": (0, 0, -1)}


def cena(dx, dy, dz, tmp):
    src = FONTE.read_text(encoding="utf-8")
    corte = src.index('if (parte == "berco")')  # descarta a saída do arquivo, mantém os módulos
    codigo = src[:corte].replace("include <../lib/padroes.scad>", "include <" + str(RAIZ / "lib" / "padroes.scad").replace(chr(92), "/") + ">") + f"""
intersection() {{
    berco();
    translate([{dx}, {dy}, {dz}]) maquete_celular();
}}
"""
    arq = tmp / "v.scad"
    arq.write_text(codigo, encoding="utf-8")
    return arq


def volume(dx, dy, dz, tmp):
    arq = cena(dx, dy, dz, tmp)
    saida = tmp / "v.stl"
    if saida.exists():
        saida.unlink()
    subprocess.run([OPENSCAD, "--backend=manifold", "--export-format", "binstl", "-o", str(saida), str(arq)],
                   capture_output=True, text=True, timeout=120)
    if not saida.exists():
        return 0.0  # interseção vazia: o OpenSCAD não gera geometria
    tri = malha.ler_stl_binario(saida)
    return malha.volume_de_triangulos(tri) if tri else 0.0


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        print(f"volume do celular parado (deve ser ~0 dentro da folga): {volume(0, 0, 0, tmp):.2f} mm3")
        for nome, (x, y, z) in DIRECOES.items():
            livre_ate = None
            bateu_em = None
            for i in range(1, LIMITE + 1):
                d = i * PASSO
                v = volume(x * d, y * d, z * d, tmp)
                if v > TOLERANCIA_MM3:
                    bateu_em = d
                    break
            if bateu_em is None:
                print(f"{nome}: LIVRE até {LIMITE} mm (o celular sai por aqui)")
            else:
                print(f"{nome}: bloqueado após {bateu_em - PASSO:.0f} mm de folga (bate em {bateu_em:.0f} mm)")


main()
