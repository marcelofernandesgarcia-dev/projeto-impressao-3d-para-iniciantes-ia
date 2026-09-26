"""Testes das quatro vistas padrão (scripts/vistas.py)."""

import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import vistas as v  # noqa: E402
from test_fase4b import TEM_OPENSCAD  # noqa: E402

PNG = b"\x89PNG\r\n\x1a\n"


class TestCaixaECamera(unittest.TestCase):
    def test_centro_e_maior_dimensao(self):
        centro, maior = v.centro_e_tamanho({"min": [0, 0, 0], "max": [10, 20, 30]})
        self.assertEqual(centro, [5, 10, 15])
        self.assertEqual(maior, 30)

    def test_caixa_invalida_ou_vazia_e_recusada(self):
        for caixa in (None, {}, {"min": [0, 0, 0]}, {"min": [0, 0], "max": [1, 1]}, {"min": [0, 0, 0], "max": [0, 0, 0]},
                      {"min": [5, 5, 5], "max": [1, 1, 1]}, {"min": ["a", 0, 0], "max": [1, 1, 1]}):
            with self.subTest(caixa=caixa):
                with self.assertRaises(v.ErroVistas):
                    v.centro_e_tamanho(caixa)

    def test_argumentos_das_quatro_vistas(self):
        for nome, projecao in (("iso", "p"), ("frente", "o"), ("direita", "o"), ("topo", "o")):
            with self.subTest(vista=nome):
                args = v.argumentos_da_vista(nome, [1, 2, 3], 100)
                self.assertTrue(args[0].startswith("--camera=1.000,2.000,3.000,"))
                self.assertTrue(args[0].endswith(f",{100 * v.FATOR_DISTANCIA:.3f}"))
                self.assertIn(f"--projection={projecao}", args)
                self.assertIn("--imgsize=1280,960", args)

    def test_vista_desconhecida_e_recusada(self):
        with self.assertRaises(v.ErroVistas):
            v.argumentos_da_vista("baixo", [0, 0, 0], 10)

    def test_pagina_html_embute_as_quatro_imagens(self):
        with tempfile.TemporaryDirectory() as tmp:
            arquivos = {}
            for nome in v.VISTAS:
                arq = Path(tmp) / f"{nome}.png"
                arq.write_bytes(PNG + b"x")
                arquivos[nome] = arq
            html = v.pagina_html("Teste", arquivos)
        self.assertEqual(html.count("data:image/png;base64,"), 4)
        self.assertIn("<title>Teste</title>", html)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestGeracao(unittest.TestCase):
    def executar(self, *argv):
        saida, erro = io.StringIO(), io.StringIO()
        with redirect_stdout(saida), redirect_stderr(erro):
            codigo = v.principal(list(argv))
        return codigo, saida.getvalue(), erro.getvalue()

    def test_gera_as_quatro_vistas_e_a_pagina(self):
        with tempfile.TemporaryDirectory() as tmp:
            scad = Path(tmp) / "cubo.scad"
            scad.write_text("cube([10, 20, 30]);\n", encoding="utf-8")
            codigo, saida, erro = self.executar(str(scad), "--saida", str(Path(tmp) / "v"), "--html")
            self.assertEqual(codigo, 0, erro)
            for nome in v.VISTAS:
                png = Path(tmp) / "v" / f"cubo_{nome}.png"
                self.assertTrue(png.exists(), nome)
                self.assertTrue(png.read_bytes().startswith(PNG), nome)
            self.assertTrue((Path(tmp) / "v" / "cubo_vistas.html").exists())

    def test_definicao_do_openscad_chega_ao_modelo(self):
        with tempfile.TemporaryDirectory() as tmp:
            scad = Path(tmp) / "p.scad"
            scad.write_text("lado = 5;\ncube(lado);\n", encoding="utf-8")
            caixa = v.caixa_do_modelo(v.ciclo.carregar_json(v.RAIZ / "config" / "projeto.json"), scad, ["lado=40"])
            self.assertAlmostEqual(caixa["max"][0] - caixa["min"][0], 40, places=3)

    def test_erros_arquivo_ausente_modelo_vazio_e_sintaxe(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.executar(str(Path(tmp) / "nao_existe.scad"))[0], 2)
            vazio = Path(tmp) / "vazio.scad"
            vazio.write_text("// nada\n", encoding="utf-8")
            codigo, _, erro = self.executar(str(vazio), "--saida", str(Path(tmp) / "v"))
            self.assertEqual(codigo, 2)
            self.assertIn("ERRO", erro)
            ruim = Path(tmp) / "ruim.scad"
            ruim.write_text("cube(;\n", encoding="utf-8")
            self.assertEqual(self.executar(str(ruim), "--saida", str(Path(tmp) / "v2"))[0], 2)


if __name__ == "__main__":
    unittest.main()
