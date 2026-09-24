"""Testes do letreiro "PAPAI é fo#a!" v2: duas cores (palavra + frase que se encaixam), em pé."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import ciclo  # noqa: E402
from test_fase4b import TEM_OPENSCAD, rodar_ciclo  # noqa: E402


def partes(dados):
    return {p["parte"]: p for p in dados[-1]["partes"]}


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestLetreiroV2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.codigo, cls.erros, cls.dados = rodar_ciclo("letreiro_papai_v2", "--conjunto", "padrao")
        cls.p = partes(cls.dados)

    def test_padrao_e_aprovado_pelo_ciclo(self):
        self.assertEqual(self.codigo, ciclo.OK, self.erros)

    def test_palavra_e_uma_peca_fechada_e_cabe_na_impressora(self):
        p = self.p["palavra"]
        x, y, z = p["medidas_mm"]
        self.assertEqual((p["componentes"], p["arestas_abertas"], p["arestas_nao_manifold"]), (1, 0, 0))
        self.assertEqual(z, 20)
        self.assertTrue(100 <= x <= 180 and 40 <= y <= 60, (x, y))

    def test_frase_e_uma_peca_de_10_mm(self):
        p = self.p["frase"]
        self.assertEqual((p["componentes"], p["medidas_mm"][2]), (1, 10))

    def test_palavra_e_frase_imprimem_sem_suporte(self):
        for nome in ("palavra", "frase"):
            self.assertLessEqual(self.p[nome]["balanco_mm2"], 1.0, nome)

    def test_frase_sobrepoe_a_palavra_e_ultrapassa_a_borda_direita(self):
        x_montado = self.p["montado"]["medidas_mm"][0]
        x_palavra = self.p["palavra"]["medidas_mm"][0]
        self.assertGreater(x_montado, x_palavra)
        self.assertLess(x_montado, 180)

    def test_montado_tem_25_mm_de_profundidade(self):
        self.assertEqual(self.p["montado"]["medidas_mm"][2], 25)

    def test_nao_ha_interferencia_entre_a_frase_e_o_bolso(self):
        """Se a frase invadisse a palavra, a união teria menos volume que a soma das partes."""
        soma = self.p["palavra"]["volume_mm3"] + self.p["frase"]["volume_mm3"]
        self.assertAlmostEqual(self.p["montado"]["volume_mm3"] / soma, 1.0, delta=1e-4)

    def test_em_pe_o_letreiro_e_estavel_e_a_base_fica_na_mesa(self):
        e = self.p["em_pe"]
        self.assertGreaterEqual(e["angulo_tombamento_graus"], 15)
        x, profundidade, altura = e["medidas_mm"]
        self.assertAlmostEqual(altura, self.p["palavra"]["medidas_mm"][1], places=2)
        self.assertAlmostEqual(profundidade, 25, places=2)

    def test_a_frase_nao_desce_abaixo_da_base_da_palavra(self):
        """Em pé, nada pode passar da mesa: a altura em pé é a da palavra (48 mm), não maior."""
        self.assertAlmostEqual(self.p["em_pe"]["medidas_mm"][2], self.p["palavra"]["medidas_mm"][1], places=2)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestLetreiroV2Erros(unittest.TestCase):
    def test_sem_floreio_nem_fechamento_a_frase_se_parte(self):
        codigo, erros, dados = rodar_ciclo("letreiro_papai_v2", "--conjunto", "sem_floreio_nem_fechamento", "--partes", "frase")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertGreater(partes(dados)["frase"]["componentes"], 1)
        self.assertIn("peça(s) separada(s)", erros)

    def test_letreiro_fino_demais_tomba_em_pe(self):
        codigo, erros, dados = rodar_ciclo("letreiro_papai_v2", "--conjunto", "fino_demais", "--partes", "em_pe")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertLess(partes(dados)["em_pe"]["angulo_tombamento_graus"], 15)
        self.assertIn("pouco estável", erros)

    def test_folga_negativa_e_barrada_pelo_modelo(self):
        """O parâmetro do conjunto chega ao modelo (-D, mesmo sendo variável não literal) e a folga negativa,
        que faria a frase invadir a palavra, é barrada pelo assert em vez de gerar a peça padrão em silêncio."""
        codigo, _, dados = rodar_ciclo("letreiro_papai_v2", "--conjunto", "interferente", "--partes", "palavra")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)

    def test_fundo_do_bolso_abaixo_da_parede_minima_e_barrado(self):
        codigo, _, _ = rodar_ciclo("letreiro_papai_v2", "--conjunto", "fundo_do_bolso_fino")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)

    def test_encaixe_maior_que_a_espessura_da_frase_e_barrado(self):
        codigo, _, _ = rodar_ciclo("letreiro_papai_v2", "--conjunto", "encaixe_maior_que_a_frase")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)

    def test_floreio_mais_fino_que_a_parede_minima_e_barrado(self):
        codigo, _, _ = rodar_ciclo("letreiro_papai_v2", "--conjunto", "floreio_fino")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)


if __name__ == "__main__":
    unittest.main()
