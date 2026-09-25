"""Testes da skill openscad-parametrico: novo_modelo.py, lint_scad.py e o piloto (sem OpenSCAD)."""

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / ".claude" / "skills" / "openscad-parametrico"


def carregar(nome):
    spec = importlib.util.spec_from_file_location(nome, SKILL / "scripts" / f"{nome}.py")
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome] = modulo
    spec.loader.exec_module(modulo)
    return modulo


novo = carregar("novo_modelo")
lint = carregar("lint_scad")


def codigos(texto):
    return [c for _, c, _ in lint.analisar(texto)]


class TestNovoModelo(unittest.TestCase):
    def preparar(self, tmp):
        raiz = Path(tmp)
        (raiz / "modelos").mkdir()
        (raiz / "params").mkdir()
        return raiz

    def test_cria_tres_arquivos_preenchidos(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self.preparar(tmp)
            novo.criar("suporte_x", [60, 40.5, 30], raiz=raiz)
            scad = (raiz / "modelos" / "suporte_x.scad").read_text(encoding="utf-8")
            self.assertIn("comprimento = 60;", scad)
            self.assertIn("largura = 40.5;", scad)
            self.assertNotIn("__", scad)
            esperado = json.loads((raiz / "params" / "suporte_x.esperado.json").read_text(encoding="utf-8"))
            self.assertEqual(esperado["tudo"]["medidas"], [60, 40.5, 30])
            json.loads((raiz / "params" / "suporte_x.json").read_text(encoding="utf-8"))
            meta = json.loads((raiz / "params" / "suporte_x.meta.json").read_text(encoding="utf-8"))
            self.assertEqual((meta["maturidade"], meta["criticidade"], meta["apresentado_como"]), ("M1", "C1", "rascunho"))

    def test_criticidade_informada_vai_para_o_meta(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self.preparar(tmp)
            novo.criar("suporte_x", [60, 40, 30], raiz=raiz, criticidade="C3")
            meta = json.loads((raiz / "params" / "suporte_x.meta.json").read_text(encoding="utf-8"))
            self.assertEqual(meta["criticidade"], "C3")
            self.assertNotIn("__", json.dumps(meta))

    def test_criticidade_invalida(self):
        with self.assertRaises(novo.ErroUso):
            novo.validar("ok_nome", [1, 1, 1], "C9")

    def test_nao_sobrescreve(self):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = self.preparar(tmp)
            novo.criar("suporte_x", [10, 10, 10], raiz=raiz)
            with self.assertRaises(novo.ErroUso):
                novo.criar("suporte_x", [10, 10, 10], raiz=raiz)

    def test_rejeita_nome_e_medida_invalidos(self):
        for nome, caixa in [("Maiuscula", [1, 1, 1]), ("a", [1, 1, 1]), ("../x", [1, 1, 1]),
                            ("ok_nome", [0, 1, 1]), ("ok_nome", [181, 1, 1]), ("ok_nome", [-5, 1, 1]),
                            ("ok_nome", [1, 1])]:
            with self.subTest(nome=nome, caixa=caixa):
                with self.assertRaises(novo.ErroUso):
                    novo.validar(nome, caixa)


class TestLint(unittest.TestCase):
    def test_transformacao_com_ponto_e_virgula(self):
        self.assertIn("L1", codigos("translate([1,0,0]);\ncube(1);"))

    def test_transformacao_valida_nao_avisa(self):
        self.assertNotIn("L1", codigos('color("gray", 0.4) cube([1,2,3]);\ntranslate([1,0,0]) cube(1);'))

    def test_variavel_redefinida(self):
        self.assertIn("L2", codigos("a = 5; // mm\na = 9; // mm"))

    def test_parte_sem_assert(self):
        self.assertIn("L4", codigos('parte = "tudo"; // escolha'))
        self.assertNotIn("L4", codigos('parte = "tudo"; // escolha\nassert(parte == "tudo");'))

    def test_maquete_na_saida(self):
        self.assertIn("L5", codigos("maquete_celular();"))
        self.assertNotIn("L5", codigos('if (parte == "c") %maquete_celular();'))

    def test_parametro_sem_comentario(self):
        self.assertIn("L6", codigos("largura = 10;"))
        self.assertNotIn("L6", codigos("largura = 10; // mm"))

    def test_esqueleto_e_piloto_sem_avisos(self):
        for caminho in [SKILL / "esqueleto" / "modelo.scad", RAIZ / "modelos" / "suporte_celular_moto.scad",
                        RAIZ / "modelos" / "suporte_celular_moto_v2.scad"]:
            with self.subTest(caminho=caminho.name):
                self.assertEqual(lint.analisar(caminho.read_text(encoding="utf-8")), [])

    def test_arquivo_inexistente_devolve_2(self):
        self.assertEqual(lint.principal(["nao_existe.scad"]), 2)
        self.assertEqual(lint.principal([]), 2)


class TestPiloto(unittest.TestCase):
    def test_maquetes_fora_da_peca_impressa(self):
        texto = (RAIZ / "modelos" / "suporte_celular_moto.scad").read_text(encoding="utf-8")
        self.assertIn("%maquete_celular()", texto)
        self.assertIn("%maquete_guidao()", texto)
        self.assertIn("PROVISÓRIO", texto)

    def test_esperado_coerente_com_parametros(self):
        esperado = json.loads((RAIZ / "params" / "suporte_celular_moto.esperado.json").read_text(encoding="utf-8"))
        largura_berco = 82.8 + 2 * 1 + 2 * 2.4  # capa robusta + folga por lado + paredes
        self.assertAlmostEqual(esperado["berco"]["medidas"][0], largura_berco, places=6)
        raio = (22 + 1) / 2
        corda = 2 * (raio ** 2 - (raio - 9) ** 2) ** 0.5
        self.assertAlmostEqual(esperado["apoio"]["medidas"][1], corda + 16, places=1)
        self.assertEqual(esperado["tudo"]["componentes"], 2)

    def test_ranhura_do_guidao_livre_do_apoio(self):
        raio = (22 + 1) / 2
        corda = 2 * (raio ** 2 - (raio - 9) ** 2) ** 0.5
        borda_ranhura = raio + 10 - 3.5 / 2
        self.assertGreater(borda_ranhura, (corda + 16) / 2)


if __name__ == "__main__":
    unittest.main()
