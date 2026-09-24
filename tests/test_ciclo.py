"""Testes de integração do ciclo: usam o OpenSCAD real; são ignorados se ele não estiver instalado."""

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import ciclo  # noqa: E402

CFG = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")
TEM_OPENSCAD = Path(CFG["openscad"]["executavel"]).exists()


def rodar(*argumentos):
    """Executa o ciclo silenciando a saída e devolve (código, manifesto ou None)."""
    with tempfile.TemporaryDirectory() as pasta:
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            codigo = ciclo.principal([*argumentos, "--saida", pasta])
        manifesto = Path(pasta) / "manifesto.json"
        dados = json.loads(manifesto.read_text(encoding="utf-8")) if manifesto.exists() else None
    return codigo, dados


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestCiclo(unittest.TestCase):
    def test_gera_placa_e_confere_medidas(self):
        codigo, manifesto = rodar("placa_teste", "--conjunto", "padrao", "--sem-png")
        self.assertEqual(codigo, ciclo.OK)
        entrada = manifesto[-1]
        self.assertEqual(entrada["resultado"], "ok")
        medidas = {p["parte"]: p["medidas_mm"] for p in entrada["partes"]}
        self.assertEqual(medidas["tudo"], [150, 50, 4])
        self.assertEqual(medidas["placa"], [150, 50, 3])
        self.assertEqual(medidas["texto"][2], 1)

    def test_determinismo_mesmo_scad_gera_mesmo_stl(self):
        _, primeiro = rodar("placa_teste", "--conjunto", "padrao", "--sem-png")
        _, segundo = rodar("placa_teste", "--conjunto", "padrao", "--sem-png")
        hashes = lambda m: {p["parte"]: p["sha256"] for p in m[-1]["partes"]}
        self.assertEqual(hashes(primeiro), hashes(segundo))

    def test_motores_geram_mesma_caixa_envolvente(self):
        codigo, manifesto = rodar("placa_teste", "--comparar-motores", "--partes", "tudo", "--sem-png")
        self.assertEqual(codigo, ciclo.OK)
        self.assertEqual(len(manifesto[-1]["partes"]), 2)

    def test_erro_medida_diferente_do_esperado_reprova(self):
        with tempfile.TemporaryDirectory() as pasta:
            errado = Path(pasta) / "errado.json"
            errado.write_text(json.dumps({"tudo": [150, 50, 5]}), encoding="utf-8")
            codigo, manifesto = rodar("placa_teste", "--esperado", str(errado), "--sem-png")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertEqual(manifesto[-1]["resultado"], "reprovado")

    def test_erro_escareado_de_8_mm_e_barrado_pelo_modelo(self):
        codigo, _ = rodar("placa_teste", "--conjunto", "escareado_8mm", "--sem-png")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)

    def test_erro_peca_maior_que_o_volume_e_barrada(self):
        codigo, _ = rodar("placa_teste", "--conjunto", "comprido_181", "--sem-png")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)


def pids_openscad():
    """PIDs de processos openscad em execução (Windows)."""
    import subprocess
    saida = subprocess.run(["tasklist", "/FI", "IMAGENAME eq openscad.exe", "/FO", "CSV", "/NH"],
                           capture_output=True, text=True, check=False).stdout
    return {linha.split('","')[1] for linha in saida.splitlines() if linha.count('","') >= 1}


@unittest.skipUnless(TEM_OPENSCAD and os.name == "nt", "requer OpenSCAD no Windows")
class TestTempoLimite(unittest.TestCase):
    def test_execucao_lenta_e_interrompida_sem_deixar_processo_orfao(self):
        import time
        antes = pids_openscad()
        with tempfile.TemporaryDirectory() as pasta:
            cfg = json.loads(json.dumps(CFG))
            cfg["openscad"]["tempo_limite_segundos"] = 2
            caminho = Path(pasta) / "cfg.json"
            caminho.write_text(json.dumps(cfg), encoding="utf-8")
            inicio = time.time()
            codigo, _ = rodar("grade_furos", "--conjunto", "padrao", "--motor", "cgal",
                              "--sem-png", "--config", str(caminho))
            duracao = time.time() - inicio
        time.sleep(1)
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)
        self.assertLess(duracao, 30, "o limite de tempo não interrompeu a execução")
        self.assertEqual(pids_openscad() - antes, set(), "sobrou processo openscad.exe")


class TestValorScad(unittest.TestCase):
    def test_tipos_basicos(self):
        self.assertEqual(ciclo.valor_scad(True), "true")
        self.assertEqual(ciclo.valor_scad(False), "false")
        self.assertEqual(ciclo.valor_scad(3), "3")
        self.assertEqual(ciclo.valor_scad(0.15), "0.15")
        self.assertEqual(ciclo.valor_scad(-0.35), "-0.35")

    def test_texto_escapa_aspas_e_barras(self):
        self.assertEqual(ciclo.valor_scad("PAPAI"), '"PAPAI"')
        self.assertEqual(ciclo.valor_scad('a"b'), '"a\\"b"')
        self.assertEqual(ciclo.valor_scad("c:\\x"), '"c:\\\\x"')

    def test_listas_inclusive_aninhadas_e_vazias(self):
        self.assertEqual(ciclo.valor_scad([]), "[]")
        self.assertEqual(ciclo.valor_scad([[4, 12], [1.5, "a"]]), '[[4,12],[1.5,"a"]]')

    def test_erro_tipo_nao_suportado(self):
        with self.assertRaises(ciclo.regras.ErroConfiguracao):
            ciclo.valor_scad({"a": 1})
        with self.assertRaises(ciclo.regras.ErroConfiguracao):
            ciclo.valor_scad(None)

    def test_definicoes_do_conjunto_geram_um_D_por_parametro(self):
        args = ciclo.definicoes_do_conjunto("letreiro_papai_v2", "fino_demais")
        self.assertEqual(args.count("-D"), 3)
        self.assertIn("altura_palavra=8", args)
        self.assertIn("profundidade_encaixe=3", args)

    def test_erro_conjunto_inexistente(self):
        with self.assertRaises(ciclo.regras.ErroConfiguracao):
            ciclo.definicoes_do_conjunto("letreiro_papai_v2", "nao_existe_zzz")

    def test_erro_modelo_sem_arquivo_de_parametros(self):
        with self.assertRaises(ciclo.regras.ErroConfiguracao):
            ciclo.definicoes_do_conjunto("modelo_sem_params_zzz", "padrao")


class TestUso(unittest.TestCase):
    def test_erro_modelo_inexistente(self):
        codigo, _ = rodar("nao_existe")
        self.assertEqual(codigo, ciclo.ERRO_USO)

    def test_erro_configuracao_com_json_invalido(self):
        with tempfile.TemporaryDirectory() as pasta:
            ruim = Path(pasta) / "ruim.json"
            ruim.write_text("{ isto nao e json", encoding="utf-8")
            codigo, _ = rodar("placa_teste", "--config", str(ruim))
        self.assertEqual(codigo, ciclo.ERRO_USO)

    def test_erro_conjunto_inexistente_nao_gera_modelo_padrao_em_silencio(self):
        codigo, manifesto = rodar("placa_teste", "--conjunto", "inexistente_no_arquivo_zzz", "--sem-png")
        self.assertEqual(codigo, ciclo.ERRO_USO)
        self.assertIsNone(manifesto)


if __name__ == "__main__":
    unittest.main()
