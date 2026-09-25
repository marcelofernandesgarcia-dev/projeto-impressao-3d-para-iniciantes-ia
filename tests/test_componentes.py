"""Testes da F2: catálogo de componentes e plausibilidade."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import componentes  # noqa: E402
import regras  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
CFG = json.loads((RAIZ / "config" / "projeto.json").read_text(encoding="utf-8"))
FAIXAS = CFG["componentes"]["faixas_plausiveis_mm"]

DIM = {"valor": 22, "unidade": "mm", "natureza": "informado", "fonte": "usuário", "data": "2026-09-24"}
COMP = {"nome": "guidao_x", "categoria": "guidao", "descricao": "teste", "dimensoes": {"diametro": DIM}}


class TestPlausibilidade(unittest.TestCase):
    def test_dentro_da_faixa(self):
        self.assertTrue(componentes.avaliar_dimensao("guidao", "diametro", {"valor": 22}, FAIXAS).ok)

    def test_limites_da_faixa_sao_aceitos(self):
        minimo, maximo = FAIXAS["guidao.diametro"]
        for v in (minimo, maximo):
            self.assertTrue(componentes.avaliar_dimensao("guidao", "diametro", {"valor": v}, FAIXAS).ok)

    def test_guidao_de_450_mm_e_recusado(self):  # o erro de entrada real de 24/09/2026
        r = componentes.avaliar_dimensao("guidao", "diametro", {"valor": 450}, FAIXAS)
        self.assertFalse(r.ok)
        self.assertIn("confirme", r.mensagem)

    def test_cinta_de_250_mm_e_recusada(self):
        self.assertFalse(componentes.avaliar_dimensao("cinta", "largura", {"valor": 250}, FAIXAS).ok)

    def test_valor_ligeiramente_fora_tambem_pede_confirmacao(self):
        maximo = FAIXAS["guidao.diametro"][1]
        self.assertFalse(componentes.avaliar_dimensao("guidao", "diametro", {"valor": maximo + 0.1}, FAIXAS).ok)

    def test_confirmacao_explicita_libera_valor_fora_da_faixa(self):
        ok = componentes.avaliar_dimensao("guidao", "diametro",
                                          {"valor": 45, "confirmado": True, "confirmacao": "usuário, 24/09/2026"}, FAIXAS)
        self.assertTrue(ok.ok)
        self.assertIn("confirmado", ok.mensagem)

    def test_confirmado_sem_texto_de_confirmacao_nao_basta(self):
        for extra in ({"confirmado": True}, {"confirmado": True, "confirmacao": "  "}, {"confirmado": False, "confirmacao": "x"}):
            with self.subTest(extra=extra):
                self.assertFalse(componentes.avaliar_dimensao("guidao", "diametro", {"valor": 45, **extra}, FAIXAS).ok)

    def test_sem_faixa_definida_passa_com_aviso_na_mensagem(self):
        r = componentes.avaliar_dimensao("ventilador", "diametro", {"valor": 9999}, FAIXAS)
        self.assertTrue(r.ok)
        self.assertIn("sem faixa", r.mensagem)

    def test_faixas_invalidas(self):
        for ruim in ([1, 2], {"a": [1, 2]}, {"a.b": [5, 1]}, {"a.b": [0, 1]}, {"a.b": [1]}, {"a.b": ["x", 2]}):
            with self.subTest(ruim=ruim):
                with self.assertRaises(regras.ErroConfiguracao):
                    componentes.validar_faixas(ruim)
        self.assertEqual(componentes.validar_faixas(None), {})


class TestValidarComponente(unittest.TestCase):
    def com(self, **mudancas):
        dim = {**DIM, **mudancas.pop("dim", {})}
        return {**COMP, "dimensoes": {"diametro": dim}, **mudancas}

    def test_componente_valido(self):
        self.assertIsNotNone(componentes.validar_componente(COMP))

    def test_erros_de_estrutura(self):
        casos = [
            None, [], {}, self.com(nome="Guidao"), self.com(categoria=""), self.com(descricao=None), self.com(dimensoes={}),
            self.com(dim={"valor": -1}), self.com(dim={"valor": 0}), self.com(dim={"valor": "22"}), self.com(dim={"valor": True}),
            self.com(dim={"unidade": "cm"}), self.com(dim={"natureza": "achismo"}), self.com(dim={"fonte": ""}),
            self.com(dim={"data": "24/09/2026"}), self.com(dim={"incerteza_mm": -0.1}), self.com(dim={"confirmado": "sim"}),
        ]
        for caso in casos:
            with self.subTest(caso=str(caso)[:80]):
                with self.assertRaises(regras.ErroConfiguracao):
                    componentes.validar_componente(caso)

    def test_medida_exige_metodo_e_incerteza(self):
        with self.assertRaises(regras.ErroConfiguracao):
            componentes.validar_componente(self.com(dim={"natureza": "medido"}))
        componentes.validar_componente(self.com(dim={"natureza": "medido", "metodo": "paquímetro", "incerteza_mm": 0.05}))

    def test_zonas(self):
        componentes.validar_componente(self.com(zonas_livres={"camera": {"estado": "pendente", "motivo": "sem posição"},
                                                              "usb": {"estado": "definida", "caixa": [0, 0, 0, 10, 5, 3]}}))
        for ruim in ({"camera": {"estado": "pendente"}}, {"camera": {"estado": "definida"}},
                     {"camera": {"estado": "definida", "caixa": [1, 2, 3]}}, {"camera": {"estado": "talvez"}}, {"camera": 5}, []):
            with self.subTest(ruim=ruim):
                with self.assertRaises(regras.ErroConfiguracao):
                    componentes.validar_componente(self.com(zonas_livres=ruim))

    def test_avisos_listam_nao_medido_e_zonas_pendentes(self):
        comp = self.com(zonas_livres={"camera": {"estado": "pendente", "motivo": "sem posição"}})
        avisos = componentes.avisos_do_componente(comp)
        self.assertEqual(len(avisos), 2)
        medido = self.com(dim={"natureza": "medido", "metodo": "paquímetro", "incerteza_mm": 0.05})
        self.assertEqual(componentes.avisos_do_componente(medido), [])


class TestCatalogoReal(unittest.TestCase):
    def test_todo_componente_do_catalogo_e_valido_e_plausivel(self):
        catalogo = componentes.carregar_catalogo()
        self.assertIn("galaxy_a57_capa_robusta", catalogo)
        for nome, comp in catalogo.items():
            for rotulo, veredito in componentes.avaliar_componente(comp, FAIXAS):
                with self.subTest(componente=nome, dimensao=rotulo):
                    self.assertTrue(veredito.ok, veredito.mensagem)

    def test_catalogo_nao_diz_medido_o_que_nao_foi_medido(self):
        for nome, comp in componentes.carregar_catalogo().items():
            for campo, d in comp["dimensoes"].items():
                with self.subTest(componente=nome, dimensao=campo):
                    self.assertNotEqual(d["natureza"], "medido")   # nada foi medido no objeto real até aqui

    def test_nome_do_arquivo_deve_ser_o_do_componente(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "outro.json").write_text(json.dumps(COMP), encoding="utf-8")
            with self.assertRaises(regras.ErroConfiguracao):
                componentes.carregar_catalogo(tmp)

    def test_arquivo_ilegivel(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "quebrado.json").write_text("{nao e json", encoding="utf-8")
            with self.assertRaises(regras.ErroConfiguracao):
                componentes.carregar_catalogo(tmp)


class TestVinculos(unittest.TestCase):
    CAT = {"c": {"dimensoes": {"largura": {"valor": 82.8}}}}

    def test_valores_padrao_do_scad(self):
        texto = "a = 5;\nb = 12.5; // mm\nc = a * 2;\n  d = 3;\ne = -1.5;\n"
        self.assertEqual(componentes.valores_padrao_scad(texto), {"a": 5.0, "b": 12.5, "e": -1.5})

    def test_confere_diverge_e_inexistente(self):
        ok = componentes.conferir_vinculos({"x": "c.largura"}, "x = 82.8;", self.CAT)
        self.assertTrue(ok[0][1].ok)
        diverge = componentes.conferir_vinculos({"x": "c.largura"}, "x = 80;", self.CAT)
        self.assertFalse(diverge[0][1].ok)
        self.assertIn("uma só fonte", diverge[0][1].mensagem)
        sem_literal = componentes.conferir_vinculos({"x": "c.largura"}, "x = y * 2;", self.CAT)
        self.assertFalse(sem_literal[0][1].ok)
        for ref in ("nao_existe.largura", "c.nao_existe"):
            self.assertFalse(componentes.conferir_vinculos({"x": ref}, "x = 1;", self.CAT)[0][1].ok)

    def test_modelos_reais_conferem_com_o_catalogo(self):
        for modelo in ("suporte_celular_moto", "suporte_celular_moto_v2"):
            resultados, avisos = componentes.verificar_modelo(modelo, FAIXAS)
            self.assertTrue(resultados)
            for nome, v in resultados:
                with self.subTest(modelo=modelo, item=nome):
                    self.assertTrue(v.ok, v.mensagem)
            self.assertTrue(avisos)   # há dimensões estimadas e zonas pendentes: o usuário precisa ver

    def test_modelo_sem_vinculos_nao_reprova(self):
        self.assertEqual(componentes.verificar_modelo("placa_teste", FAIXAS), ([], []))

    def test_divergencia_entre_scad_e_catalogo_reprova(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "componentes").mkdir()
            (raiz / "modelos").mkdir()
            (raiz / "componentes" / "guidao_x.json").write_text(json.dumps(COMP), encoding="utf-8")
            (raiz / "componentes" / "vinculos.json").write_text(json.dumps({"m": {"diam": "guidao_x.diametro"}}), encoding="utf-8")
            (raiz / "modelos" / "m.scad").write_text("diam = 45;", encoding="utf-8")
            resultados, _ = componentes.verificar_modelo("m", FAIXAS, raiz=raiz)
            self.assertTrue(any(not v.ok for _, v in resultados))

    def test_valor_implausivel_no_catalogo_reprova_o_modelo(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            (raiz / "componentes").mkdir()
            (raiz / "modelos").mkdir()
            ruim = {**COMP, "dimensoes": {"diametro": {**DIM, "valor": 450}}}
            (raiz / "componentes" / "guidao_x.json").write_text(json.dumps(ruim), encoding="utf-8")
            (raiz / "componentes" / "vinculos.json").write_text(json.dumps({"m": {"diam": "guidao_x.diametro"}}), encoding="utf-8")
            (raiz / "modelos" / "m.scad").write_text("diam = 450;", encoding="utf-8")
            resultados, _ = componentes.verificar_modelo("m", FAIXAS, raiz=raiz)
            falhas = [v.mensagem for _, v in resultados if not v.ok]
            self.assertEqual(len(falhas), 1)
            self.assertIn("450", falhas[0])


if __name__ == "__main__":
    unittest.main()
