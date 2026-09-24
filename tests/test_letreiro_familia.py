"""Testes do letreiro FAMÍLIA (duas cores, em pé): coração vermelho + escrita preta em uma peça só."""

import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import ciclo  # noqa: E402
import regras  # noqa: E402
from test_fase4b import TEM_OPENSCAD, rodar_ciclo  # noqa: E402

RAIZ = ciclo.RAIZ


def partes(dados):
    return {p["parte"]: p for p in dados[-1]["partes"]}


class TestPrivacidade(unittest.TestCase):
    def test_arquivo_local_de_nomes_esta_no_gitignore(self):
        linhas = (RAIZ / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn("params/*.local.json", linhas)

    def test_arquivos_versionados_so_tem_marcadores_de_nomes(self):
        modelo = (RAIZ / "modelos" / "letreiro_familia.scad").read_text(encoding="utf-8")
        self.assertIn('nomes = ["NOME1", "NOME2", "NOME3", "NOME4"]', modelo)
        versionados = ciclo.carregar_json(RAIZ / "params" / "letreiro_familia.json")["parameterSets"]
        for nome, conjunto in versionados.items():
            for item in conjunto.get("nomes", []):
                self.assertLessEqual(len(item), 1, f"conjunto versionado '{nome}' não pode ter nome de pessoa")


class TestResolverConjunto(unittest.TestCase):
    VERSIONADOS = {"A": {"x": 1, "y": 2}, "B": {"x": 3}}

    def test_conjunto_versionado(self):
        self.assertEqual(regras.resolver_conjunto("A", self.VERSIONADOS, {}), {"x": 1, "y": 2})

    def test_local_herda_da_base_e_sobrescreve(self):
        locais = {"A_real": {"_base": "A", "y": 9, "z": 5}}
        self.assertEqual(regras.resolver_conjunto("A_real", self.VERSIONADOS, locais), {"x": 1, "y": 9, "z": 5})

    def test_local_sem_base_vale_sozinho_e_nao_altera_o_original(self):
        locais = {"L": {"k": 1}}
        self.assertEqual(regras.resolver_conjunto("L", self.VERSIONADOS, locais), {"k": 1})
        regras.resolver_conjunto("A", self.VERSIONADOS, {"A_real": {"_base": "A"}})
        self.assertEqual(self.VERSIONADOS["A"], {"x": 1, "y": 2})

    def test_erro_base_inexistente_e_conjunto_inexistente(self):
        with self.assertRaises(regras.ErroConfiguracao):
            regras.resolver_conjunto("R", self.VERSIONADOS, {"R": {"_base": "Z"}})
        with self.assertRaises(regras.ErroConfiguracao) as ctx:
            regras.resolver_conjunto("nada", self.VERSIONADOS, {"L": {}})
        self.assertIn("disponíveis: A, B, L", str(ctx.exception))


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestLetreiroFamilia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.codigo, cls.erros, cls.dados = rodar_ciclo("letreiro_familia", "--conjunto", "A_bloco")
        cls.p = partes(cls.dados)

    def test_padrao_e_aprovado_pelo_ciclo(self):
        self.assertEqual(self.codigo, ciclo.OK, self.erros)

    def test_coracao_e_escrita_sao_uma_peca_fechada_cada(self):
        for nome in ("coracao", "escrita"):
            p = self.p[nome]
            self.assertEqual((p["componentes"], p["arestas_abertas"], p["arestas_nao_manifold"]), (1, 0, 0), nome)

    def test_escrita_e_uma_peca_so_com_palavra_barra_e_nomes(self):
        # 1 componente prova que o acento, as letras, os quatro nomes e a barra de ligação estão todos unidos
        self.assertEqual(self.p["escrita"]["componentes"], 1)

    def test_medidas_das_pecas(self):
        self.assertEqual(self.p["coracao"]["medidas_mm"][2], 12)
        self.assertEqual(self.p["escrita"]["medidas_mm"][2], 44)
        self.assertEqual(self.p["montado"]["medidas_mm"][2], 52)
        self.assertLessEqual(max(self.p["montado"]["medidas_mm"][:2]), 180)

    def test_pecas_imprimem_sem_suporte(self):
        for nome in ("coracao", "escrita"):
            self.assertLessEqual(self.p[nome]["balanco_mm2"], 1.0, nome)

    def test_sem_interferencia_e_registrada_pelo_ciclo(self):
        soma = self.p["coracao"]["volume_mm3"] + self.p["escrita"]["volume_mm3"]
        self.assertAlmostEqual(self.p["montado"]["volume_mm3"] / soma, 1.0, delta=1e-4)
        self.assertIn("interferência", [v["regra"] for v in self.p["montado"]["verificacoes"]])

    def test_em_pe_e_estavel_e_a_base_fica_na_mesa(self):
        e = self.p["em_pe"]
        self.assertGreaterEqual(e["angulo_tombamento_graus"], 15)
        self.assertAlmostEqual(e["medidas_mm"][2], self.p["coracao"]["medidas_mm"][1], places=2)

    def test_coracao_nasce_da_linha_de_base_da_palavra(self):
        # a ponta do coração está em y = 0 (a mesa, em pé): a altura em pé é a do coração, sem sobra abaixo da palavra
        self.assertAlmostEqual(self.p["em_pe"]["medidas_mm"][2], self.p["coracao"]["medidas_mm"][1], places=2)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestVariantes(unittest.TestCase):
    def test_variantes_de_layout_e_de_estilo_dos_nomes_sao_aprovadas(self):
        for conjunto in ("B_bloco", "A_cursiva", "B_cursiva"):
            codigo, erros, dados = rodar_ciclo("letreiro_familia", "--conjunto", conjunto)
            self.assertEqual(codigo, ciclo.OK, f"{conjunto}: {erros}")
            self.assertGreaterEqual(partes(dados)["em_pe"]["angulo_tombamento_graus"], 15, conjunto)

    @unittest.skipUnless((RAIZ / "params" / "letreiro_familia.local.json").exists(), "sem arquivo local de nomes")
    def test_conjuntos_locais_com_nomes_reais_tambem_passam(self):
        locais = ciclo.carregar_json(RAIZ / "params" / "letreiro_familia.local.json")["parameterSets"]
        for conjunto in locais:
            codigo, erros, _ = rodar_ciclo("letreiro_familia", "--conjunto", conjunto)
            self.assertEqual(codigo, ciclo.OK, f"{conjunto}: {erros}")


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestErros(unittest.TestCase):
    def test_tudo_em_uma_linha_nao_cabe_na_mesa_e_e_reprovado(self):
        codigo, erros, _ = rodar_ciclo("letreiro_familia", "--conjunto", "C_uma_linha")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertIn("excede o volume", erros)

    def test_parametros_invalidos_sao_barrados_pelo_modelo(self):
        for conjunto in ("fundo_do_bolso_fino", "barra_fina", "folga_negativa", "quatro_nomes_e_meio"):
            codigo, _, _ = rodar_ciclo("letreiro_familia", "--conjunto", conjunto, "--partes", "escrita")
            self.assertEqual(codigo, ciclo.ERRO_OPENSCAD, conjunto)


if __name__ == "__main__":
    unittest.main()
