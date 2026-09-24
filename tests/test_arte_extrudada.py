"""Testes da arte em camadas de cor (Fase 4c): regras puras e modelo arte_exemplo."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import ciclo  # noqa: E402
import regras  # noqa: E402
from test_fase4b import TEM_OPENSCAD, rodar_ciclo  # noqa: E402


class TestRegrasCamadaDeCor(unittest.TestCase):
    def test_aceita_espessura_igual_ou_maior_que_o_minimo(self):
        self.assertTrue(regras.camada_de_cor_aceitavel(0.8, 0.8).ok)
        self.assertTrue(regras.camada_de_cor_aceitavel(2, 0.8).ok)

    def test_reprova_espessura_menor_que_o_minimo(self):
        r = regras.camada_de_cor_aceitavel(0.79, 0.8)
        self.assertFalse(r.ok)
        self.assertIn("abaixo do mínimo", r.mensagem)

    def test_erro_com_dados_invalidos(self):
        for espessura, minimo in ((None, 0.8), (1, None), (1, 0), (1, -0.5)):
            self.assertFalse(regras.camada_de_cor_aceitavel(espessura, minimo).ok, (espessura, minimo))

    def test_campo_camada_de_cor_do_esperado(self):
        self.assertTrue(regras.camada_de_cor_esperada({"medidas": [1, 1, 1], "camada_de_cor": True}))
        self.assertFalse(regras.camada_de_cor_esperada([1, 1, 1]))
        self.assertFalse(regras.camada_de_cor_esperada({"medidas": [1, 1, 1]}))
        with self.assertRaises(regras.ErroConfiguracao):
            regras.camada_de_cor_esperada({"camada_de_cor": "sim"})

    def test_configuracao_recusa_camada_minima_nao_positiva(self):
        cfg = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")
        cfg["regras"]["camada_cor_min_mm"] = 0
        with self.assertRaises(regras.ErroConfiguracao):
            regras.validar_configuracao(cfg)


class TestRegrasInterferencia(unittest.TestCase):
    def test_volume_igual_a_soma_nao_interfere(self):
        self.assertTrue(regras.sem_interferencia(100.0, [60.0, 40.0]).ok)

    def test_tolerancia_relativa_pequena_e_aceita(self):
        self.assertTrue(regras.sem_interferencia(100.005, [60.0, 40.0], 1e-4).ok)

    def test_volume_menor_que_a_soma_indica_sobreposicao(self):
        r = regras.sem_interferencia(95.0, [60.0, 40.0])
        self.assertFalse(r.ok)
        self.assertIn("interferem", r.mensagem)

    def test_erro_com_volumes_invalidos(self):
        self.assertFalse(regras.sem_interferencia(10, [0, 0]).ok)
        self.assertFalse(regras.sem_interferencia(None, [1, 2]).ok)

    def test_campo_soma_de_partes(self):
        self.assertEqual(regras.soma_de_partes_esperada({"soma_de_partes": ["a", "b"]}), ["a", "b"])
        self.assertIsNone(regras.soma_de_partes_esperada([1, 1, 1]))
        for ruim in (["a"], "a", ["a", 2]):
            with self.assertRaises(regras.ErroConfiguracao):
                regras.soma_de_partes_esperada({"soma_de_partes": ruim})


def partes(dados):
    return {p["parte"]: p for p in dados[-1]["partes"]}


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestArteExemplo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.codigo, cls.erros, cls.dados = rodar_ciclo("arte_exemplo", "--conjunto", "padrao")
        cls.p = partes(cls.dados)

    def test_padrao_e_aprovado_pelo_ciclo(self):
        self.assertEqual(self.codigo, ciclo.OK, self.erros)

    def test_svg_chega_em_milimetros_e_cada_camada_e_uma_peca(self):
        self.assertEqual(self.p["cor_1"]["medidas_mm"], [36, 34, 3])
        self.assertEqual(self.p["cor_2"]["medidas_mm"], [12, 12, 2])
        for nome in ("cor_1", "cor_2"):
            self.assertEqual(self.p[nome]["componentes"], 1, nome)

    def test_volume_da_estrela_confere_com_a_area_do_poligono(self):
        # área do polígono da estrela (shoelace) = 435,83 mm2; x 3 mm de altura
        self.assertAlmostEqual(self.p["cor_1"]["volume_mm3"], 435.83 * 3, delta=0.5)

    def test_volume_do_circulo_confere_com_a_geometria(self):
        # círculo r=6 com 64 lados no OpenSCAD: perto de pi*36*2 (com polígono inscrito, um pouco menor)
        self.assertAlmostEqual(self.p["cor_2"]["volume_mm3"], 3.14159 * 36 * 2, delta=4)

    def test_camadas_imprimem_sem_suporte_na_mesa(self):
        for nome in ("cor_1", "cor_2"):
            self.assertLessEqual(self.p[nome]["balanco_mm2"], 1.0, nome)

    def test_montado_soma_as_camadas_e_tem_5_mm(self):
        self.assertEqual(self.p["montado"]["medidas_mm"][2], 5)
        soma = self.p["cor_1"]["volume_mm3"] + self.p["cor_2"]["volume_mm3"]
        self.assertAlmostEqual(self.p["montado"]["volume_mm3"] / soma, 1.0, delta=1e-4)

    def test_ciclo_registra_a_verificacao_de_interferencia(self):
        nomes = [v["regra"] for v in self.p["montado"]["verificacoes"]]
        self.assertIn("interferência", nomes)
        self.assertIn("camada de cor", [v["regra"] for v in self.p["cor_1"]["verificacoes"]])


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestArteExemploErros(unittest.TestCase):
    def test_camada_mais_fina_que_o_minimo_e_barrada_pelo_modelo(self):
        codigo, _, _ = rodar_ciclo("arte_exemplo", "--conjunto", "camada_fina_demais")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)

    def test_svg_inexistente_nao_gera_arte_em_silencio(self):
        codigo, _, dados = rodar_ciclo("arte_exemplo", "--conjunto", "camada_inexistente", "--partes", "cor_2")
        # sem o arquivo, o OpenSCAD não produz geometria: o ciclo precisa reprovar, nunca aprovar uma peça vazia
        self.assertNotEqual(codigo, ciclo.OK)


if __name__ == "__main__":
    unittest.main()
