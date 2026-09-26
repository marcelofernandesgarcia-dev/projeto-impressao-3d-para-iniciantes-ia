"""Testes da F0: maturidade (M0 a M5) e criticidade (C0 a C3) das peças."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import ciclo  # noqa: E402
import regras  # noqa: E402

CFG = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")
TABELA = {"C0": "M4", "C1": "M4", "C2": "M5", "C3": "M5"}


class TestNormalizarMeta(unittest.TestCase):
    def test_meta_valida_com_padrao_de_apresentacao(self):
        meta = regras.normalizar_meta({"maturidade": "M2", "criticidade": "C1"})
        self.assertEqual(meta["apresentado_como"], "rascunho")

    def test_nao_altera_a_entrada(self):
        entrada = {"maturidade": "M2", "criticidade": "C1"}
        regras.normalizar_meta(entrada)
        self.assertNotIn("apresentado_como", entrada)

    def test_campos_faltando_e_valores_invalidos(self):
        casos = [
            None, [], "M2", {}, {"maturidade": "M2"}, {"criticidade": "C1"},
            {"maturidade": "M6", "criticidade": "C1"}, {"maturidade": "m2", "criticidade": "C1"},
            {"maturidade": "M2", "criticidade": "C4"},
            {"maturidade": "M2", "criticidade": "C1", "apresentado_como": "aprovado"},
        ]
        for caso in casos:
            with self.subTest(caso=caso):
                with self.assertRaises(regras.ErroConfiguracao):
                    regras.normalizar_meta(caso)


class TestPortaoDeFidelidade(unittest.TestCase):
    BASE = {"maturidade": "M3", "criticidade": "C0", "origem_da_ideia": "rascunho_do_autor", "referencias": ["Nota"]}
    FIDELIDADE = {"alternativas": 2, "prancha": "stl/pranchas/x.png", "checklist": "Checklist x", "resultado": "aprovada"}

    def test_m2_nao_exige_fidelidade(self):
        regras.normalizar_meta({**self.BASE, "maturidade": "M2"})

    def test_m3_com_fidelidade_completa_passa(self):
        regras.normalizar_meta({**self.BASE, "fidelidade": self.FIDELIDADE})

    def test_m3_sem_fidelidade_ou_incompleta_reprova(self):
        ruins = [None, "x", {}, {**self.FIDELIDADE, "alternativas": 1}, {**self.FIDELIDADE, "alternativas": True},
                 {**self.FIDELIDADE, "prancha": " "}, {**self.FIDELIDADE, "checklist": None},
                 {**self.FIDELIDADE, "resultado": "talvez"}, {**self.FIDELIDADE, "resultado": "ajustar"},
                 {**self.FIDELIDADE, "resultado": "voltar"}]
        for fid in ruins:
            with self.subTest(fid=fid):
                meta = dict(self.BASE)
                if fid is not None:
                    meta["fidelidade"] = fid
                with self.assertRaises(regras.ErroConfiguracao):
                    regras.normalizar_meta(meta)

    def test_origem_sem_rascunho_ou_imagem_nao_exige(self):
        regras.normalizar_meta({"maturidade": "M4", "criticidade": "C0", "origem_da_ideia": "proprio"})

    def test_mensagem_aponta_a_skill(self):
        with self.assertRaises(regras.ErroConfiguracao) as ctx:
            regras.normalizar_meta(self.BASE)
        self.assertIn("ideia-para-peca-3d", str(ctx.exception))


class TestRotuloPermitido(unittest.TestCase):
    def meta(self, maturidade, criticidade, apresentado="produto"):
        return {"maturidade": maturidade, "criticidade": criticidade, "apresentado_como": apresentado}

    def test_rascunho_nunca_e_barrado(self):
        for m in regras.MATURIDADES:
            for c in regras.CRITICIDADES:
                with self.subTest(m=m, c=c):
                    self.assertTrue(regras.rotulo_permitido(self.meta(m, c, "rascunho"), TABELA).ok)

    def test_produto_exige_o_minimo_da_criticidade(self):
        self.assertFalse(regras.rotulo_permitido(self.meta("M2", "C3"), TABELA).ok)   # o caso do suporte de moto
        self.assertFalse(regras.rotulo_permitido(self.meta("M4", "C3"), TABELA).ok)
        self.assertTrue(regras.rotulo_permitido(self.meta("M5", "C3"), TABELA).ok)
        self.assertTrue(regras.rotulo_permitido(self.meta("M4", "C1"), TABELA).ok)    # igualdade ao mínimo é aceita
        self.assertFalse(regras.rotulo_permitido(self.meta("M3", "C0"), TABELA).ok)

    def test_mensagem_de_erro_diz_o_que_fazer(self):
        msg = regras.rotulo_permitido(self.meta("M2", "C3"), TABELA).mensagem
        self.assertIn("M5", msg)
        self.assertIn("rascunho", msg)

    def test_meta_invalida_levanta_erro(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.rotulo_permitido({"maturidade": "X"}, TABELA)


class TestTabelaDeConfiguracao(unittest.TestCase):
    def test_configuracao_real_e_valida(self):
        regras.validar_configuracao(CFG)
        regras.validar_tabela_produto_minimo(CFG["maturidade"]["produto_minimo"])

    def test_tabela_incompleta_ou_com_nivel_invalido(self):
        for ruim in [None, {}, {"C0": "M4"}, {**TABELA, "C9": "M1"}, {**TABELA, "C3": "M9"}, {**TABELA, "C3": 5}]:
            with self.subTest(ruim=ruim):
                with self.assertRaises(regras.ErroConfiguracao):
                    regras.validar_tabela_produto_minimo(ruim)

    def test_configuracao_com_tabela_ruim_e_recusada(self):
        cfg = {**CFG, "maturidade": {"produto_minimo": {"C0": "M4"}}}
        with self.assertRaises(regras.ErroConfiguracao):
            regras.validar_configuracao(cfg)


class TestMetaDosModelos(unittest.TestCase):
    def test_todo_modelo_declara_maturidade_e_criticidade(self):
        for scad in sorted((ciclo.RAIZ / "modelos").glob("*.scad")):
            with self.subTest(modelo=scad.stem):
                meta, veredito = ciclo.verificar_meta(CFG, scad.stem)
                self.assertIsNotNone(meta, f"params/{scad.stem}.meta.json ausente")
                self.assertTrue(veredito.ok, veredito.mensagem)

    def test_modelo_sem_meta_reprova(self):
        meta, veredito = ciclo.verificar_meta(CFG, "modelo_que_nao_existe")
        self.assertIsNone(meta)
        self.assertFalse(veredito.ok)
        self.assertIn("meta.json", veredito.mensagem)

    def test_nenhum_modelo_existente_se_apresenta_como_produto(self):
        # Nada foi impresso nem validado em uso: nenhum modelo pode estar como M4/M5 nem como "produto".
        for scad in (ciclo.RAIZ / "modelos").glob("*.scad"):
            meta, _ = ciclo.verificar_meta(CFG, scad.stem)
            with self.subTest(modelo=scad.stem):
                self.assertNotEqual(meta["apresentado_como"], "produto")
                self.assertLess(int(meta["maturidade"][1]), 4)

    def test_suporte_de_moto_e_c3_e_rascunho(self):
        meta, _ = ciclo.verificar_meta(CFG, "suporte_celular_moto")
        self.assertEqual((meta["maturidade"], meta["criticidade"]), ("M2", "C3"))


if __name__ == "__main__":
    unittest.main()
