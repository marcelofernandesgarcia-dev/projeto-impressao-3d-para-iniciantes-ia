"""Testes da comparação de malhas por IoU (scripts/comparar_malhas.py)."""

import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import ciclo  # noqa: E402
import comparar_malhas as c  # noqa: E402
from test_fase4b import TEM_OPENSCAD  # noqa: E402

CFG = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")


class TestFormula(unittest.TestCase):
    def test_valores_conhecidos(self):
        self.assertAlmostEqual(c.iou(1000, 1000, 1000), 1.0)
        self.assertAlmostEqual(c.iou(1000, 1000, 500), 1 / 3)
        self.assertAlmostEqual(c.iou(1000, 8000, 1000), 0.125)
        self.assertEqual(c.iou(1000, 1000, 0), 0.0)

    def test_entradas_invalidas(self):
        for args in ((0, 10, 0), (10, -1, 0), (10, 10, -1), (10, 10, 11)):
            with self.subTest(args=args):
                with self.assertRaises(c.ErroComparacao):
                    c.iou(*args)

    def test_deslocamento_para_alinhar(self):
        caixa_a = ((0, 0, 0), (10, 10, 10))
        caixa_b = ((100, 0, 0), (120, 10, 10))
        self.assertEqual(c.deslocamento_para_alinhar(caixa_a, caixa_b), (-105.0, 0.0, 0.0))


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestComMalhas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.pasta = Path(cls.tmp.name)
        formas = {"a": "cube(10);", "igual": "cube(10);", "meio": "translate([5, 0, 0]) cube(10);",
                  "longe": "translate([100, 0, 0]) cube(10);", "grande": "cube(20);"}
        for nome, codigo in formas.items():
            scad = cls.pasta / f"{nome}.scad"
            scad.write_text(codigo + "\n", encoding="utf-8")
            saida, texto = ciclo.executar_openscad(CFG, ["--backend=manifold", "--export-format", "binstl",
                                                         "-o", str(cls.pasta / f"{nome}.stl"), str(scad)])
            assert saida == 0, texto

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def stl(self, nome):
        return self.pasta / f"{nome}.stl"

    def test_iguais_deslocado_e_disjunto(self):
        self.assertAlmostEqual(c.comparar(CFG, self.stl("a"), self.stl("igual"))["iou"], 1.0, places=4)
        self.assertAlmostEqual(c.comparar(CFG, self.stl("a"), self.stl("meio"))["iou"], 1 / 3, places=3)
        self.assertEqual(c.comparar(CFG, self.stl("a"), self.stl("longe"))["iou"], 0.0)

    def test_alinhar_recupera_a_mesma_forma_deslocada(self):
        self.assertAlmostEqual(c.comparar(CFG, self.stl("a"), self.stl("longe"), alinhar=True)["iou"], 1.0, places=4)

    def test_tamanhos_diferentes_alinhados(self):
        r = c.comparar(CFG, self.stl("a"), self.stl("grande"), alinhar=True)
        self.assertAlmostEqual(r["iou"], 0.125, places=3)
        self.assertAlmostEqual(r["sobra_de_a"], 0, places=3)
        self.assertAlmostEqual(r["falta_em_a"], 7000, places=1)

    def test_linha_de_comando_codigos_de_saida(self):
        def rodar(*argv):
            with redirect_stdout(io.StringIO()) as o, redirect_stderr(io.StringIO()) as e:
                codigo = c.principal([str(x) for x in argv])
            return codigo, o.getvalue(), e.getvalue()

        codigo, saida, _ = rodar(self.stl("a"), self.stl("igual"), "--minimo", 0.99)
        self.assertEqual(codigo, 0)
        self.assertIn("IoU: 1.0000", saida)
        codigo, _, erro = rodar(self.stl("a"), self.stl("meio"), "--minimo", 0.9)
        self.assertEqual((codigo, "REPROVADO" in erro), (1, True))
        self.assertEqual(rodar(self.stl("a"), self.pasta / "nao_existe.stl")[0], 2)
        self.assertEqual(rodar(self.stl("a"), self.stl("igual"), "--minimo", 2)[0], 2)

    def test_arquivo_que_nao_e_stl_e_erro_de_uso(self):
        lixo = self.pasta / "lixo.stl"
        lixo.write_bytes(b"isto nao e um stl")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(c.principal([str(self.stl("a")), str(lixo)]), 2)


if __name__ == "__main__":
    unittest.main()
