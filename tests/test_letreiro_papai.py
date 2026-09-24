"""Testes do letreiro "PAPAI é fo#a!" (primeiro letreiro do projeto)."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import ciclo  # noqa: E402
from test_fase4b import TEM_OPENSCAD, rodar_ciclo  # noqa: E402


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestLetreiroPapai(unittest.TestCase):
    def parte(self, dados):
        return dados[-1]["partes"][0]

    def test_padrao_e_uma_peca_fechada_que_cabe_na_impressora(self):
        codigo, _, dados = rodar_ciclo("letreiro_papai", "--conjunto", "padrao")
        self.assertEqual(codigo, ciclo.OK)
        p = self.parte(dados)
        x, y, z = p["medidas_mm"]
        self.assertEqual(p["componentes"], 1)
        self.assertEqual((p["arestas_abertas"], p["arestas_nao_manifold"]), (0, 0))
        self.assertEqual(z, 10)
        self.assertTrue(150 <= x <= 180, f"largura {x}")
        self.assertTrue(30 <= y <= 40, f"altura {y}")
        self.assertLessEqual(p["balanco_mm2"], 1.0)

    def test_sem_fundo_o_acento_e_os_espacos_ficam_soltos(self):
        codigo, erros, dados = rodar_ciclo("letreiro_papai", "--conjunto", "sem_fundo")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertGreater(self.parte(dados)["componentes"], 1)
        self.assertIn("peça(s) separada(s)", erros)

    def test_sem_fechamento_o_espaco_entre_palavras_separa_o_letreiro(self):
        """Regressão do defeito achado na primeira versão: contorno de 1,5 mm não cobre o espaço de 5,5 mm."""
        codigo, _, dados = rodar_ciclo("letreiro_papai", "--conjunto", "sem_fechamento")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertEqual(self.parte(dados)["componentes"], 2)

    def test_letreiro_grande_demais_e_reprovado_pelo_volume(self):
        codigo, erros, _ = rodar_ciclo("letreiro_papai", "--conjunto", "grande_demais")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertIn("volume de impressão", erros)

    def test_arredondamento_excessivo_e_barrado_pelo_modelo(self):
        codigo, _, _ = rodar_ciclo("letreiro_papai", "--conjunto", "arredondamento_excessivo")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)

    def test_contorno_zero_e_barrado_pelo_modelo(self):
        codigo, _, _ = rodar_ciclo("letreiro_papai", "--conjunto", "contorno_zero")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)


if __name__ == "__main__":
    unittest.main()
