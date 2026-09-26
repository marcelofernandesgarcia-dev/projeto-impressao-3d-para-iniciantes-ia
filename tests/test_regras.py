import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import regras  # noqa: E402

CFG_OK = {
    "openscad": {"executavel": "x", "motor_padrao": "manifold"},
    "impressora": {"volume_mm": [180, 180, 180]},
    "regras": {"parede_minima_mm": 1.2, "tolerancia_mm": 0.01,
               "angulo_balanco_max_graus": 45, "balanco_area_tolerada_mm2": 1.0},
}


class TestVolume(unittest.TestCase):
    def test_peca_dentro_do_volume(self):
        self.assertTrue(regras.cabe_no_volume([150, 50, 4], [180, 180, 180]).ok)

    def test_borda_igual_ao_limite_e_aceita(self):
        self.assertTrue(regras.cabe_no_volume([180, 180, 180], [180, 180, 180]).ok)

    def test_borda_um_centesimo_acima_reprova(self):
        r = regras.cabe_no_volume([180.01, 50, 4], [180, 180, 180])
        self.assertFalse(r.ok)
        self.assertIn("X=180.01", r.mensagem)

    def test_erro_dimensao_negativa(self):
        self.assertFalse(regras.cabe_no_volume([-1, 50, 4], [180, 180, 180]).ok)

    def test_erro_dimensao_ausente(self):
        self.assertFalse(regras.cabe_no_volume([150, None, 4], [180, 180, 180]).ok)

    def test_erro_numero_de_eixos(self):
        self.assertFalse(regras.cabe_no_volume([150, 50], [180, 180, 180]).ok)


class TestBalancoAceitavel(unittest.TestCase):
    def test_sem_balanco_e_aceito(self):
        self.assertTrue(regras.balanco_aceitavel(0.0, 1.0, 45).ok)

    def test_borda_igual_a_tolerancia_e_aceito(self):
        self.assertTrue(regras.balanco_aceitavel(1.0, 1.0, 45).ok)

    def test_borda_um_pouco_acima_reprova(self):
        r = regras.balanco_aceitavel(1.01, 1.0, 45)
        self.assertFalse(r.ok)
        self.assertIn("45", r.mensagem)

    def test_erro_area_negativa_ou_ausente(self):
        self.assertFalse(regras.balanco_aceitavel(-1, 1.0, 45).ok)
        self.assertFalse(regras.balanco_aceitavel(None, 1.0, 45).ok)

    def test_configuracao_rejeita_angulo_invalido(self):
        cfg = {**CFG_OK, "regras": {**CFG_OK["regras"], "angulo_balanco_max_graus": 95}}
        with self.assertRaises(regras.ErroConfiguracao):
            regras.validar_configuracao(cfg)


class TestEstabilidadeRegra(unittest.TestCase):
    def test_estavel(self):
        self.assertTrue(regras.estabilidade_aceitavel(34.0, 15).ok)

    def test_borda_igual_ao_minimo_e_aceita(self):
        self.assertTrue(regras.estabilidade_aceitavel(15.0, 15).ok)

    def test_borda_um_pouco_abaixo_reprova(self):
        r = regras.estabilidade_aceitavel(14.9, 15)
        self.assertFalse(r.ok)
        self.assertIn("pouco estável", r.mensagem)

    def test_angulo_zero_ou_negativo_tomba_sozinha(self):
        for ruim in (0, -3):
            r = regras.estabilidade_aceitavel(ruim, 15)
            self.assertFalse(r.ok)
            self.assertIn("tomba sozinha", r.mensagem)

    def test_erro_dados_invalidos(self):
        self.assertFalse(regras.estabilidade_aceitavel(None, 15).ok)
        self.assertFalse(regras.estabilidade_aceitavel(20, 0).ok)

    def test_em_pe_esperado(self):
        self.assertTrue(regras.em_pe_esperado({"medidas": [1, 2, 3], "em_pe": True}))
        self.assertFalse(regras.em_pe_esperado({"medidas": [1, 2, 3]}))
        self.assertFalse(regras.em_pe_esperado([1, 2, 3]))

    def test_erro_em_pe_nao_booleano(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.em_pe_esperado({"medidas": [1, 2, 3], "em_pe": "sim"})

    def test_configuracao_rejeita_angulo_de_tombamento_invalido(self):
        cfg = {**CFG_OK, "regras": {**CFG_OK["regras"], "angulo_tombamento_min_graus": 95}}
        with self.assertRaises(regras.ErroConfiguracao):
            regras.validar_configuracao(cfg)


class TestNormalizarEsperado(unittest.TestCase):
    def test_lista_e_peca_imprimivel(self):
        self.assertEqual(regras.normalizar_esperado([150, 50, 4]), ([150, 50, 4], True))

    def test_dicionario_marca_vista_de_conferencia(self):
        self.assertEqual(regras.normalizar_esperado({"medidas": [300, 50, 8], "imprimivel": False}),
                         ([300, 50, 8], False))

    def test_borda_dicionario_sem_imprimivel_assume_verdadeiro(self):
        self.assertEqual(regras.normalizar_esperado({"medidas": [1, 2, 3]}), ([1, 2, 3], True))

    def test_erro_dicionario_sem_medidas(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.normalizar_esperado({"imprimivel": False})

    def test_erro_imprimivel_nao_booleano(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.normalizar_esperado({"medidas": [1, 2, 3], "imprimivel": "nao"})

    def test_erro_quantidade_de_medidas(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.normalizar_esperado([1, 2])

    def test_erro_tipo_invalido(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.normalizar_esperado("150x50")


class TestParede(unittest.TestCase):
    def test_parede_acima_do_minimo(self):
        self.assertTrue(regras.parede_valida(1.4, 1.2).ok)

    def test_borda_igual_ao_minimo_e_aceita(self):
        self.assertTrue(regras.parede_valida(1.2, 1.2).ok)

    def test_borda_1_19_reprova(self):
        self.assertFalse(regras.parede_valida(1.19, 1.2).ok)

    def test_caso_real_do_escareado_de_8_mm(self):
        # 3 mm de espessura menos 1,85 mm de profundidade do escareado de 8 mm
        self.assertFalse(regras.parede_valida(3 - 1.85, 1.2).ok)

    def test_erro_parede_negativa_ou_nula(self):
        self.assertFalse(regras.parede_valida(-0.1, 1.2).ok)
        self.assertFalse(regras.parede_valida(None, 1.2).ok)


class TestDimensoes(unittest.TestCase):
    def test_confere_dentro_da_tolerancia(self):
        self.assertTrue(regras.dimensoes_conferem([150, 50, 4.005], [150, 50, 4], 0.01).ok)

    def test_diverge_alem_da_tolerancia(self):
        r = regras.dimensoes_conferem([150, 50, 4.02], [150, 50, 4], 0.01)
        self.assertFalse(r.ok)
        self.assertIn("Z", r.mensagem)

    def test_esperado_none_nao_e_verificado(self):
        self.assertTrue(regras.dimensoes_conferem([79.3, 17.7, 1], [None, None, 1], 0.01).ok)

    def test_erro_tolerancia_negativa(self):
        self.assertFalse(regras.dimensoes_conferem([1, 1, 1], [1, 1, 1], -0.1).ok)

    def test_erro_quantidade_de_valores(self):
        self.assertFalse(regras.dimensoes_conferem([1, 1], [1, 1, 1], 0.01).ok)

    def test_motores_equivalentes(self):
        self.assertTrue(regras.motores_equivalentes([150, 50, 4], [150, 50, 4], 0.01).ok)
        self.assertFalse(regras.motores_equivalentes([150, 50, 4], [150, 50, 3], 0.01).ok)


class TestConfiguracao(unittest.TestCase):
    def test_configuracao_valida(self):
        self.assertIs(regras.validar_configuracao(CFG_OK), CFG_OK)

    def test_erro_campo_ausente(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.validar_configuracao({"openscad": {}})

    def test_erro_volume_invalido(self):
        cfg = {**CFG_OK, "impressora": {"volume_mm": [180, 0, 180]}}
        with self.assertRaises(regras.ErroConfiguracao):
            regras.validar_configuracao(cfg)

    def test_erro_motor_desconhecido(self):
        cfg = {**CFG_OK, "openscad": {"executavel": "x", "motor_padrao": "xyz"}}
        with self.assertRaises(regras.ErroConfiguracao):
            regras.validar_configuracao(cfg)


class TestFolgasDeEncaixe(unittest.TestCase):
    OK = {"press": 0.15, "close": 0.25, "slide": 0.30, "loose": 0.40}

    def test_tabela_valida_e_a_da_config_real(self):
        self.assertEqual(regras.validar_folgas_encaixe(dict(self.OK)), self.OK)
        import json
        from pathlib import Path
        cfg = json.loads((Path(__file__).resolve().parent.parent / "config" / "projeto.json").read_text(encoding="utf-8"))
        regras.validar_configuracao(cfg)
        self.assertEqual(cfg["regras"]["folgas_encaixe_mm"], self.OK)

    def test_recusa_chaves_erradas_valores_ruins_e_ordem_trocada(self):
        ruins = [None, [], {}, {"press": 0.15}, {**self.OK, "extra": 1.0},
                 {**self.OK, "press": 0}, {**self.OK, "close": -0.1}, {**self.OK, "slide": "0,3"}, {**self.OK, "loose": True},
                 {**self.OK, "press": 0.30},                     # press igual a slide: fora de ordem
                 {"press": 0.4, "close": 0.3, "slide": 0.2, "loose": 0.1}]
        for tabela in ruins:
            with self.subTest(tabela=tabela):
                with self.assertRaises(regras.ErroConfiguracao):
                    regras.validar_folgas_encaixe(tabela)


if __name__ == "__main__":
    unittest.main()
