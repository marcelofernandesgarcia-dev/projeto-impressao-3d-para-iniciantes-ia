"""Compara duas malhas STL pelo índice de sobreposição IoU (volume da interseção sobre volume da união).

Serve para conferir se uma alteração mudou a forma além do esperado (teste de regressão do design), ou o quanto um modelo se
aproxima de um STL de referência. Origem da ideia: Guia Mestre do usuário, seção 5 (comparação de malhas com nota de acurácia).
Usa o mesmo motor de interseção da verificação espacial (scripts/espacial.py), com a mesma regra de segurança: erro ou aviso do
OpenSCAD é falha da comparação, nunca um resultado.

Uso:
    python scripts/comparar_malhas.py A.stl B.stl [--alinhar] [--minimo 0.95]
      --alinhar   desloca B para que o centro da caixa envolvente coincida com o de A antes de comparar
      --minimo    exige IoU mínimo (0 a 1); abaixo dele o código de saída é 1
Códigos de saída: 0 ok; 1 IoU abaixo do mínimo; 2 erro de uso ou de geração. Só biblioteca padrão.
"""

import argparse
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import ciclo  # noqa: E402
import espacial  # noqa: E402
import malha  # noqa: E402


class ErroComparacao(Exception):
    pass


def iou(volume_a, volume_b, volume_interseccao):
    """IoU a partir dos três volumes. Recusa volumes inválidos (negativos, nulos ou interseção maior que uma das malhas)."""
    if volume_a <= 0 or volume_b <= 0:
        raise ErroComparacao("as duas malhas precisam ter volume positivo")
    if volume_interseccao < 0:
        raise ErroComparacao("volume de interseção negativo")
    tolerancia = 1e-6 * max(volume_a, volume_b)
    if volume_interseccao > min(volume_a, volume_b) + tolerancia:
        raise ErroComparacao("a interseção não pode ser maior que a menor das malhas: medição inconsistente")
    inter = min(volume_interseccao, volume_a, volume_b)
    return inter / (volume_a + volume_b - inter)


def deslocamento_para_alinhar(caixa_a, caixa_b):
    """Vetor que leva o centro da caixa de B ao centro da caixa de A."""
    return tuple(((a0 + a1) - (b0 + b1)) / 2 for (a0, a1), (b0, b1) in zip(zip(*caixa_a), zip(*caixa_b)))


def comparar(cfg, a, b, alinhar=False):
    a, b = Path(a), Path(b)
    for arq in (a, b):
        if not arq.is_file():
            raise ErroComparacao(f"arquivo não encontrado: {arq}")
    try:
        va, vb = malha.volume_do_stl(a), malha.volume_do_stl(b)
        caixa_a, caixa_b = espacial.caixa_do_stl(a), espacial.caixa_do_stl(b)
    except (malha.ErroMalha, espacial.ErroEspacial) as erro:
        raise ErroComparacao(f"STL ilegível: {erro}") from erro
    dx, dy, dz = deslocamento_para_alinhar(caixa_a, caixa_b) if alinhar else (0.0, 0.0, 0.0)
    transformacao = f"translate([{dx!r},{dy!r},{dz!r}])"
    motor = espacial.Motor(lambda args: ciclo.executar_openscad(cfg, args), tolerancia_mm3=0)
    try:
        motor.autoteste(a)                                    # sentinela: se A contra ela mesma não tem volume, o motor está cego
        inter = motor.volume(espacial.cena_interseccao(a, b, [transformacao]))
    except espacial.ErroEspacial as erro:
        raise ErroComparacao(str(erro)) from erro
    inter = min(inter, va, vb)                                # arredondamento do STL pode passar de 1e-9; a checagem fica em iou()
    return {"iou": iou(va, vb, inter), "volume_a": va, "volume_b": vb, "volume_interseccao": inter,
            "sobra_de_a": va - inter, "falta_em_a": vb - inter, "alinhado": alinhar}


def principal(argv=None):
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("a")
    p.add_argument("b")
    p.add_argument("--alinhar", action="store_true")
    p.add_argument("--minimo", type=float, help="IoU mínimo aceito, entre 0 e 1")
    args = p.parse_args(argv)
    if args.minimo is not None and not 0 <= args.minimo <= 1:
        print("ERRO: --minimo deve estar entre 0 e 1", file=sys.stderr)
        return 2
    try:
        cfg = ciclo.carregar_json(RAIZ / "config" / "projeto.json")
        r = comparar(cfg, args.a, args.b, args.alinhar)
    except (ErroComparacao, OSError) as erro:
        print(f"ERRO: {erro}", file=sys.stderr)
        return 2
    print(f"IoU: {r['iou']:.4f} ({r['iou'] * 100:.2f}%)")
    print(f"volume A: {r['volume_a']:.2f} mm3 | volume B: {r['volume_b']:.2f} mm3 | interseção: {r['volume_interseccao']:.2f} mm3")
    print(f"sobra em A (só A): {r['sobra_de_a']:.2f} mm3 | falta em A (só B): {r['falta_em_a']:.2f} mm3"
          + (" | B alinhado ao centro de A" if r["alinhado"] else ""))
    if args.minimo is not None and r["iou"] < args.minimo:
        print(f"REPROVADO: IoU {r['iou']:.4f} abaixo do mínimo {args.minimo}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(principal())
