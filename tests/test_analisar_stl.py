import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import analisar_stl  # noqa: E402
import malha  # noqa: E402
import regras  # noqa: E402
from test_malha import cubo  # noqa: E402

TOPO_OK = {"triangulos_validos": 12, "arestas_abertas": 0, "arestas_nao_manifold": 0, "componentes": 1}
VOLUME = [180, 180, 180]


def avaliar(**mudancas):
    argumentos = dict(topologia=TOPO_OK, dimensoes_mm=[50, 50, 50], volume_impressora=VOLUME, balanco_mm2=0.0,
                      balanco_tolerado_mm2=1.0, angulo_graus=45, aviso_unidade=None)
    argumentos.update(mudancas)
    return regras.avaliar_analise(**argumentos)


class TestAvaliarAnalise(unittest.TestCase):
    def test_malha_boa_e_aprovada_sem_avisos(self):
        r = avaliar()
        self.assertTrue(r["ok"])
        self.assertEqual((r["erros"], r["avisos"]), ([], []))

    def test_malha_aberta_e_erro(self):
        r = avaliar(topologia={**TOPO_OK, "arestas_abertas": 3})
        self.assertFalse(r["ok"])
        self.assertIn("malha aberta", r["erros"][0])

    def test_nao_manifold_e_erro(self):
        self.assertFalse(avaliar(topologia={**TOPO_OK, "arestas_nao_manifold": 1})["ok"])

    def test_peca_maior_que_o_volume_e_erro(self):
        self.assertFalse(avaliar(dimensoes_mm=[181, 50, 50])["ok"])

    def test_borda_exatamente_no_volume_e_aceita(self):
        self.assertTrue(avaliar(dimensoes_mm=[180, 180, 180])["ok"])

    def test_varias_pecas_e_apenas_aviso(self):
        r = avaliar(topologia={**TOPO_OK, "componentes": 3})
        self.assertTrue(r["ok"])
        self.assertIn("3 peças", r["avisos"][0])

    def test_balanco_acima_do_tolerado_e_aviso(self):
        r = avaliar(balanco_mm2=50.0)
        self.assertTrue(r["ok"])
        self.assertEqual(len(r["avisos"]), 1)

    def test_unidade_suspeita_e_aviso(self):
        self.assertEqual(avaliar(aviso_unidade="unidade errada")["avisos"], ["unidade errada"])

    def test_erro_sem_triangulos_validos(self):
        self.assertFalse(avaliar(topologia={**TOPO_OK, "triangulos_validos": 0})["ok"])


def executar(*argumentos):
    saida, erro = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erro):
        codigo = analisar_stl.principal(list(argumentos))
    return codigo, saida.getvalue(), erro.getvalue()


class TestCli(unittest.TestCase):
    def setUp(self):
        self._pasta = tempfile.TemporaryDirectory()
        self.pasta = Path(self._pasta.name)

    def tearDown(self):
        self._pasta.cleanup()

    def gravar(self, nome, triangulos):
        caminho = self.pasta / nome
        malha.gravar_stl_binario(triangulos, caminho)
        return str(caminho)

    def test_cubo_de_50_mm_e_aprovado(self):
        codigo, saida, _ = executar(self.gravar("c.stl", cubo(50)))
        self.assertEqual(codigo, analisar_stl.OK)
        self.assertIn("aprovado", saida)

    def test_modelo_em_escala_normalizada_gera_aviso_de_unidade_e_reescala(self):
        arquivo = self.gravar("pequeno.stl", cubo(1.0))
        codigo, saida, _ = executar(arquivo)
        self.assertEqual(codigo, analisar_stl.OK)
        self.assertIn("AVISO", saida)
        destino = str(self.pasta / "escalado.stl")
        codigo, saida, _ = executar(arquivo, "--medida", "z=122", "--saida", destino)
        self.assertEqual(codigo, analisar_stl.OK)
        self.assertEqual([round(d, 3) for d in malha.dimensoes(malha.ler_stl(destino))], [122, 122, 122])
        self.assertNotIn("AVISO: maior dimensão", saida)

    def test_saida_fica_assentada_na_mesa(self):
        arquivo = self.gravar("alto.stl", cubo(10, (5, 5, 30)))
        destino = str(self.pasta / "s.stl")
        executar(arquivo, "--medida", "x=20", "--saida", destino)
        (_, _, z0), _ = malha.caixa_envolvente(malha.ler_stl(destino))
        self.assertAlmostEqual(z0, 0.0, places=4)

    def test_malha_aberta_e_reprovada(self):
        codigo, saida, _ = executar(self.gravar("aberto.stl", cubo(50)[:-1]))
        self.assertEqual(codigo, analisar_stl.REPROVADO)
        self.assertIn("malha aberta", saida)

    def test_peca_maior_que_a_impressora_e_reprovada(self):
        codigo, _, _ = executar(self.gravar("grande.stl", cubo(200)))
        self.assertEqual(codigo, analisar_stl.REPROVADO)

    def test_relatorio_json(self):
        codigo, saida, _ = executar(self.gravar("c.stl", cubo(50)), "--json")
        dados = json.loads(saida)
        self.assertEqual(codigo, analisar_stl.OK)
        self.assertEqual(dados["componentes"], 1)
        self.assertAlmostEqual(dados["volume_mm3"], 125000.0, places=1)

    def test_erro_arquivo_inexistente(self):
        codigo, _, erro = executar(str(self.pasta / "nao_existe.stl"))
        self.assertEqual(codigo, analisar_stl.ERRO_USO)
        self.assertIn("não encontrado", erro)

    def test_erro_medida_mal_formada(self):
        codigo, _, erro = executar(self.gravar("c.stl", cubo(50)), "--medida", "122")
        self.assertEqual(codigo, analisar_stl.ERRO_USO)
        self.assertIn("EIXO=MM", erro)

    def test_erro_eixo_invalido(self):
        codigo, _, _ = executar(self.gravar("c.stl", cubo(50)), "--medida", "w=10")
        self.assertEqual(codigo, analisar_stl.ERRO_USO)

    def test_erro_saida_sem_medida(self):
        codigo, _, erro = executar(self.gravar("c.stl", cubo(50)), "--saida", str(self.pasta / "x.stl"))
        self.assertEqual(codigo, analisar_stl.ERRO_USO)
        self.assertIn("--medida", erro)

    def test_erro_configuracao_inexistente(self):
        codigo, _, _ = executar(self.gravar("c.stl", cubo(50)), "--config", str(self.pasta / "nada.json"))
        self.assertEqual(codigo, analisar_stl.ERRO_USO)

    def test_erro_configuracao_sem_secao_analise(self):
        cfg = json.loads((analisar_stl.RAIZ / "config" / "projeto.json").read_text(encoding="utf-8"))
        del cfg["analise"]
        caminho = self.pasta / "cfg.json"
        caminho.write_text(json.dumps(cfg), encoding="utf-8")
        codigo, _, erro = executar(self.gravar("c.stl", cubo(50)), "--config", str(caminho))
        self.assertEqual(codigo, analisar_stl.ERRO_USO)
        self.assertIn("analise", erro)


if __name__ == "__main__":
    unittest.main()
