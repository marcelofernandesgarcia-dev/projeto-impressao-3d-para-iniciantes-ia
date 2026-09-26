"""Testes do módulo furo_gota (lib/furos.scad) e da convenção do épsilon nas subtrações (Guia Mestre, Fase 2)."""

import json
import math
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import ciclo  # noqa: E402
import malha  # noqa: E402

CFG = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")
TEM_OPENSCAD = Path(CFG["openscad"]["executavel"]).exists()
LIB = (ciclo.RAIZ / "lib").as_posix()


def gerar(codigo, motor="manifold"):
    """Renderiza código OpenSCAD com --hardwarnings. Devolve (codigo_saida, texto, medidas, volume)."""
    with tempfile.TemporaryDirectory() as pasta:
        scad, stl, resumo = Path(pasta) / "t.scad", Path(pasta) / "t.stl", Path(pasta) / "r.json"
        scad.write_text(f"include <{LIB}/furos.scad>\n{codigo}\n", encoding="utf-8")
        saida, texto = ciclo.executar_openscad(CFG, [
            f"--backend={motor}", "--export-format", "binstl", "--hardwarnings",
            "--summary", "all", "--summary-file", str(resumo), "-o", str(stl), str(scad)])
        if saida != 0 or not resumo.exists():
            return saida, texto, None, None
        medidas = json.loads(resumo.read_text(encoding="utf-8"))["geometry"]["bounding_box"]["size"]
        return saida, texto, medidas, malha.volume_do_stl(stl)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestFuroGota(unittest.TestCase):
    def test_medidas_do_furo_e_extra(self):
        codigo, texto, m, _ = gerar("furo_gota(d = 4.5, h = 10, extra = 1);")
        self.assertEqual(codigo, 0, texto)
        self.assertAlmostEqual(m[0], 4.5, delta=0.02)                         # largura = diâmetro
        self.assertAlmostEqual(m[1], 12, delta=0.001)                         # comprimento + 2 x extra
        self.assertAlmostEqual(m[2], 4.5 / 2 + 4.5 / 2 * math.sqrt(2), delta=0.02)   # do fundo do círculo à ponta a 45 graus

    def test_volume_da_gota_bate_com_a_area_teorica(self):
        r = 2.25
        area = r * r * (1 + 3 * math.pi / 4)                                  # 270 graus de setor + losango de tangentes
        _, _, _, v = gerar("furo_gota(d = 4.5, h = 10, extra = 0);")
        self.assertAlmostEqual(v / (area * 10), 1.0, delta=0.005)

    def test_ponta_para_cima_e_eixo_em_y(self):
        codigo, _, _, v = gerar("intersection(){ furo_gota(d = 4.5, h = 10, extra = 0); translate([-5, -5, 0]) cube([10, 20, 10]); }")
        self.assertEqual(codigo, 0)
        r = 2.25
        acima = r * r * (0.5 + math.pi / 4 * 1.0)                             # metade de cima da gota: setor e triângulos
        self.assertGreater(v / 10, acima * 0.9)                               # a ponta está acima do eixo, não abaixo
        _, _, _, v_baixo = gerar("intersection(){ furo_gota(d = 4.5, h = 10, extra = 0); translate([-5, -5, -5]) cube([10, 20, 5]); }")
        self.assertLess(v_baixo, v)                                           # há mais volume acima do eixo do que abaixo

    def test_erros_de_entrada(self):
        for chamada, trecho in (("furo_gota(d = 0, h = 10);", "diâmetro"), ("furo_gota(d = 4, h = 0);", "comprimento"),
                                ("furo_gota(d = 4, h = 5, extra = -1);", "extra")):
            with self.subTest(chamada=chamada):
                codigo, texto, _, _ = gerar(chamada)
                self.assertNotEqual(codigo, 0)
                self.assertIn(trecho, texto)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestEpsilonNasSubtracoes(unittest.TestCase):
    """Guia Mestre (informado): sobrepor o corte em eps evita faces coincidentes. Confirmação nas nossas peças (Fase 2)."""

    ESPERADO = 10 * 10 * 10 - 6 * 6 * 10            # cubo furado de lado a lado

    def furo(self, eps, motor):
        return gerar(f"difference() {{ cube([10, 10, 10]); translate([2, 2, -{eps}]) cube([6, 6, 10 + 2 * {eps}]); }}", motor)

    def test_eps_de_0_01_e_de_1_geram_o_mesmo_furo_limpo_nos_dois_motores(self):
        for motor in ("manifold", "cgal"):
            for eps in (0.01, 1):
                with self.subTest(motor=motor, eps=eps):
                    codigo, texto, _, v = self.furo(eps, motor)
                    self.assertEqual(codigo, 0, texto)
                    self.assertAlmostEqual(v, self.ESPERADO, places=3)

    def test_sem_epsilon_o_manifold_tambem_fecha_a_malha_mas_a_convencao_continua(self):
        # observação registrada: com faces coincidentes (eps = 0) os dois motores fecham a malha na exportação; a convenção
        # do épsilon protege a pré-visualização e evita depender do comportamento do motor. O teste documenta o fato.
        for motor in ("manifold", "cgal"):
            with self.subTest(motor=motor):
                codigo, _, _, v = self.furo(0, motor)
                self.assertEqual(codigo, 0)
                self.assertAlmostEqual(v, self.ESPERADO, places=3)

    def test_furo_cego_com_eps_so_pela_face_de_entrada(self):
        codigo, texto, _, v = gerar("difference() { cube([10, 10, 10]); translate([2, 2, 4]) cube([6, 6, 6.01]); }")
        self.assertEqual(codigo, 0, texto)
        self.assertAlmostEqual(v, 1000 - 6 * 6 * 6, places=3)                 # o excesso de 0,01 fica fora da peça


if __name__ == "__main__":
    unittest.main()
