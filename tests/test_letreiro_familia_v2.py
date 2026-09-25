"""Testes do letreiro FAMÍLIA v2 (25/09/2026): base redonda, escrita preta, coração vermelho translúcido com luz interna.

Dois produtos com a mesma estrutura: luz de disco (kit para Bambu Lab) e luz de haste (luminária de 7 cores).
As medidas das luzes são HIPÓTESE; os testes conferem que isso continua declarado e que a geometria respeita a mesa de 180 mm.
"""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import ciclo  # noqa: E402
from test_fase4b import TEM_OPENSCAD, rodar_ciclo  # noqa: E402

RAIZ = ciclo.RAIZ
PRODUTOS = ("letreiro_familia_v2_disco", "letreiro_familia_v2_haste")
PECAS_IMPRESSAS = ("base", "escrita", "coracao", "tampa")


def partes(dados):
    return {p["parte"]: p for p in dados[-1]["partes"]}


class TestPrivacidadeEDados(unittest.TestCase):
    def test_arquivos_versionados_so_tem_marcadores_de_nomes(self):
        comum = (RAIZ / "lib" / "letreiro_familia_v2_comum.scad").read_text(encoding="utf-8")
        self.assertIn('nomes = ["NOME1", "NOME2", "NOME3", "NOME4"]', comum)
        for produto in PRODUTOS:
            conjuntos = ciclo.carregar_json(RAIZ / "params" / f"{produto}.json")["parameterSets"]
            for nome, conjunto in conjuntos.items():
                self.assertNotIn("nomes", conjunto, f"{produto}/{nome}: nomes reais só em params/*.local.json")

    def test_medidas_das_luzes_sao_hipotese_declarada(self):
        for nome in ("luz_disco_bambu", "luz_haste_7cores"):
            comp = json.loads((RAIZ / "componentes" / f"{nome}.json").read_text(encoding="utf-8"))
            for campo, dim in comp["dimensoes"].items():
                self.assertEqual(dim["natureza"], "hipotese", f"{nome}.{campo}")
                self.assertFalse(dim.get("confirmado", False), f"{nome}.{campo}")

    def test_meta_nao_apresenta_como_produto_com_medida_em_hipotese(self):
        for produto in PRODUTOS:
            meta = json.loads((RAIZ / "params" / f"{produto}.meta.json").read_text(encoding="utf-8"))
            self.assertEqual(meta["apresentado_como"], "rascunho", produto)
            self.assertIn("Imagem do LED para luz interna (FAMÍLIA v2)", meta["referencias"], produto)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestProdutos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resultado = {p: rodar_ciclo(p) for p in PRODUTOS}

    def test_ciclo_aprova_os_dois_produtos(self):
        for produto, (codigo, erros, _) in self.resultado.items():
            self.assertEqual(codigo, ciclo.OK, f"{produto}: {erros}")

    def test_cada_peca_impressa_e_fechada_e_cabe_na_mesa(self):
        for produto, (_, _, dados) in self.resultado.items():
            p = partes(dados)
            for nome in PECAS_IMPRESSAS:
                self.assertEqual((p[nome]["componentes"], p[nome]["arestas_abertas"], p[nome]["arestas_nao_manifold"]),
                                 (1, 0, 0), f"{produto}/{nome}")
                self.assertLessEqual(max(p[nome]["medidas_mm"]), 180, f"{produto}/{nome}")

    def test_pecas_imprimem_sem_suporte(self):
        for produto, (_, _, dados) in self.resultado.items():
            for nome in PECAS_IMPRESSAS:
                self.assertLessEqual(partes(dados)[nome]["balanco_mm2"], 1.0, f"{produto}/{nome}")

    def test_impressao_por_cor_cabe_em_tres_impressoes(self):
        # impressora de uma cor: cada cor sai em impressão própria. Preto: base sozinha (170 mm) e escrita + tampa lado a lado;
        # vermelho translúcido: coração. Escrita e tampa dividem a mesa se a soma das profundidades (y) e a maior largura (x) couberem.
        for produto, (_, _, dados) in self.resultado.items():
            p = partes(dados)
            x = max(p["escrita"]["medidas_mm"][0], p["tampa"]["medidas_mm"][0])
            y = p["escrita"]["medidas_mm"][1] + p["tampa"]["medidas_mm"][1] + 5      # 5 mm entre as peças
            self.assertLessEqual(max(x, y), 180, produto)

    def test_largura_da_escrita_respeita_150_mm(self):
        for produto, (_, _, dados) in self.resultado.items():
            self.assertLessEqual(partes(dados)["escrita"]["medidas_mm"][0], 150.0, produto)

    def test_requisitos_automaticos_da_luz_passam_e_os_manuais_ficam_pendentes(self):
        for produto, (_, _, dados) in self.resultado.items():
            estados = {r["id"]: r["estado"] for r in dados[-1]["requisitos"]}
            self.assertEqual((estados["R1"], estados["R2"]), ("verificado", "verificado"), produto)
            for pendente in ("R3", "R4", "R5"):
                self.assertEqual(estados[pendente], "pendente", f"{produto}/{pendente}")

    def test_ciclo_avisa_que_a_luz_e_hipotese(self):
        for produto, (_, _, dados) in self.resultado.items():
            self.assertTrue(any("hipotese" in a for a in dados[-1]["avisos"]), produto)

    def test_em_pe_nao_tomba(self):
        for produto, (_, _, dados) in self.resultado.items():
            self.assertGreaterEqual(partes(dados)["montado"]["angulo_tombamento_graus"], 15, produto)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestCasosDeErro(unittest.TestCase):
    def test_conjunto_largo_demais_e_reprovado_pelo_ciclo(self):
        # caso de borda: o coração maior faz o conjunto passar de 150 mm; a verificação do modelo deve recusar
        codigo, erros, _ = rodar_ciclo("letreiro_familia_v2_disco", "--conjunto", "largo_demais")
        self.assertNotEqual(codigo, ciclo.OK, erros)


if __name__ == "__main__":
    unittest.main()
