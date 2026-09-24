"""Testes da Fase 4b: peça de calibração de folga, texto unido e verificações de peças/malha do ciclo."""

import contextlib
import io
import json
import math
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import ciclo  # noqa: E402
import malha  # noqa: E402
import regras  # noqa: E402

CFG = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")
TEM_OPENSCAD = Path(CFG["openscad"]["executavel"]).exists()
PI = math.pi
FP = 64 / (2 * PI) * math.sin(2 * PI / 64)   # área do polígono de 64 lados / área do círculo


def scad_valor(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, str):
        return '"' + v + '"'   # o subprocess do Python já escapa as aspas ao montar a linha de comando
    if isinstance(v, (list, tuple)):
        return "[" + ",".join(scad_valor(x) for x in v) + "]"
    return repr(v)


def renderizar_modelo(nome, **definicoes):
    """Renderiza modelos/<nome>.scad com -D. Devolve (codigo, texto, triangulos ou None)."""
    with tempfile.TemporaryDirectory() as pasta:
        stl = Path(pasta) / "t.stl"
        args = ["--backend=manifold", "--export-format", "binstl", "--hardwarnings"]
        for chave, valor in definicoes.items():
            args += ["-D", f"{chave}={scad_valor(valor)}"]
        args += ["-o", str(stl), str(ciclo.RAIZ / "modelos" / f"{nome}.scad")]
        codigo, texto = ciclo.executar_openscad(CFG, args)
        return codigo, texto, (malha.ler_stl_binario(stl) if codigo == 0 else None)


def proximo(teste, obtido, esperado, tol):
    teste.assertAlmostEqual(obtido / esperado, 1.0, delta=tol, msg=f"obtido {obtido:.3f}, esperado {esperado:.3f}")


class TestRegrasNovas(unittest.TestCase):
    def test_componentes_esperados_le_o_campo(self):
        self.assertEqual(regras.componentes_esperados({"medidas": [1, 2, 3], "componentes": 1}), 1)

    def test_componentes_esperados_ausente_ou_lista_devolve_none(self):
        self.assertIsNone(regras.componentes_esperados([1, 2, 3]))
        self.assertIsNone(regras.componentes_esperados({"medidas": [1, 2, 3]}))

    def test_erro_componentes_invalidos(self):
        for ruim in (0, -1, 1.5, "1", True):
            with self.assertRaises(regras.ErroConfiguracao):
                regras.componentes_esperados({"medidas": [1, 2, 3], "componentes": ruim})

    def test_componentes_conferem_e_divergem(self):
        self.assertTrue(regras.componentes_conferem(1, 1).ok)
        r = regras.componentes_conferem(3, 1)
        self.assertFalse(r.ok)
        self.assertIn("fundiram", r.mensagem)

    def test_borda_dois_esperados_dois_obtidos(self):
        self.assertTrue(regras.componentes_conferem(2, 2).ok)
        self.assertNotIn("fundiram", regras.componentes_conferem(3, 2).mensagem)

    def test_malha_fechada(self):
        topo = {"arestas_abertas": 0, "arestas_nao_manifold": 0}
        self.assertTrue(regras.malha_fechada(topo).ok)
        self.assertFalse(regras.malha_fechada({**topo, "arestas_abertas": 1}).ok)
        self.assertFalse(regras.malha_fechada({**topo, "arestas_nao_manifold": 1}).ok)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestCalibracaoFolga(unittest.TestCase):
    FOLGAS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30]

    def test_volume_da_placa_de_soquetes_bate_com_furos_de_pino_mais_duas_folgas(self):
        codigo, _, tris = renderizar_modelo("calibracao_folga", parte="soquetes", rotulos=False, chanfro_soquete=0)
        self.assertEqual(codigo, 0)
        furos = sum(PI * ((5 + 2 * f) / 2) ** 2 * 4 for f in self.FOLGAS) * FP
        proximo(self, malha.volume_de_triangulos(tris), 82 * 26 * 4 - furos, 0.0005)

    def test_volume_da_placa_de_pinos(self):
        codigo, _, tris = renderizar_modelo("calibracao_folga", parte="pinos", rotulos=False)
        self.assertEqual(codigo, 0)
        pino = (PI * 2.5 ** 2 * 3.5 + PI * 0.5 / 3 * (2.5 ** 2 + 2.5 * 2.0 + 2.0 ** 2)) * FP
        proximo(self, malha.volume_de_triangulos(tris), 82 * 26 * 4 + 6 * pino, 0.0005)

    def test_sem_folga_no_modelo_todos_os_furos_tem_o_diametro_do_pino(self):
        codigo, _, tris = renderizar_modelo("calibracao_folga", parte="soquetes", rotulos=False,
                                            chanfro_soquete=0, folga_no_modelo=False)
        self.assertEqual(codigo, 0)
        proximo(self, malha.volume_de_triangulos(tris), 82 * 26 * 4 - 6 * PI * 2.5 ** 2 * 4 * FP, 0.0005)

    def test_furo_com_folga_e_maior_que_furo_sem_folga(self):
        _, _, com = renderizar_modelo("calibracao_folga", parte="soquetes", rotulos=False, chanfro_soquete=0)
        _, _, sem = renderizar_modelo("calibracao_folga", parte="soquetes", rotulos=False, chanfro_soquete=0,
                                      folga_no_modelo=False)
        self.assertLess(malha.volume_de_triangulos(com), malha.volume_de_triangulos(sem))

    def test_placas_tem_uma_peca_malha_fechada_e_nenhum_balanco(self):
        for parte in ("soquetes", "pinos"):
            with self.subTest(parte=parte):
                _, _, tris = renderizar_modelo("calibracao_folga", parte=parte)
                topo = malha.analisar_topologia(tris)
                self.assertEqual((topo["componentes"], topo["arestas_abertas"], topo["arestas_nao_manifold"]), (1, 0, 0))
                self.assertLessEqual(malha.area_em_balanco(tris, 45), 1.0)

    def test_borda_uma_unica_folga_funciona(self):
        codigo, _, _ = renderizar_modelo("calibracao_folga", folgas_por_lado=[0.15])
        self.assertEqual(codigo, 0)

    def test_borda_folga_zero_e_aceita(self):
        codigo, _, _ = renderizar_modelo("calibracao_folga", folgas_por_lado=[0])
        self.assertEqual(codigo, 0)

    def falha(self, trecho, **definicoes):
        codigo, texto, _ = renderizar_modelo("calibracao_folga", **definicoes)
        self.assertNotEqual(codigo, 0, "deveria reprovar")
        self.assertIn(trecho, texto)

    def test_erro_furos_muito_proximos(self):
        self.falha("parede entre furos", passo=6)

    def test_erro_folga_negativa(self):
        self.falha("folga não pode ser negativa", folgas_por_lado=[0.1, -0.05])

    def test_erro_sem_folgas(self):
        self.falha("ao menos uma folga", folgas_por_lado=[])

    def test_erro_parte_invalida(self):
        self.falha("parte inválida", parte="outra")

    def test_erro_placa_maior_que_a_impressora(self):
        self.falha("volume do A1 mini", folgas_por_lado=[0.1] * 14)

    def test_erro_largura_sem_espaco_para_o_rotulo(self):
        self.falha("largura da placa", largura_placa=14)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestTextoUnido(unittest.TestCase):
    def pecas(self, texto, espacamento):
        usos = f'use <{(ciclo.RAIZ / "lib").as_posix()}/texto_unido.scad>\ninclude <{(ciclo.RAIZ / "lib").as_posix()}/padroes.scad>\n'
        with tempfile.TemporaryDirectory() as pasta:
            scad, stl = Path(pasta) / "t.scad", Path(pasta) / "t.stl"
            scad.write_text(usos + f'texto_unido("{texto}", 10, 2, fonte_padrao, {espacamento});', encoding="utf-8")
            codigo, saida = ciclo.executar_openscad(CFG, ["--backend=manifold", "--export-format", "binstl", "-o", str(stl), str(scad)])
            if codigo != 0:
                return codigo, saida, None
            return codigo, saida, malha.analisar_topologia(malha.ler_stl_binario(stl))["componentes"]

    def test_letras_soltas_com_espacamento_1(self):
        self.assertEqual(self.pecas("ORE", 1.0)[2], 3)
        self.assertEqual(self.pecas("TESTE", 1.0)[2], 5)

    def test_letras_fundidas_com_espacamento_padrao(self):
        for palavra in ("ORE", "TESTE", "amor"):
            with self.subTest(palavra=palavra):
                self.assertEqual(self.pecas(palavra, 0.8)[2], 1)

    def test_borda_09_ainda_solta_e_085_funde_para_ore(self):
        self.assertEqual(self.pecas("ORE", 0.9)[2], 3)
        self.assertEqual(self.pecas("ORE", 0.85)[2], 1)

    def test_borda_limites_do_intervalo_sao_aceitos(self):
        self.assertEqual(self.pecas("ORE", 0.3)[0], 0)
        self.assertEqual(self.pecas("ORE", 1.5)[0], 0)

    def test_erros(self):
        for texto, esp, trecho in (("", 0.8, "texto vazio"), ("ORE", 0.29, "fora do intervalo"), ("ORE", 1.51, "fora do intervalo")):
            with self.subTest(texto=texto, espacamento=esp):
                codigo, saida, _ = self.pecas(texto, esp)
                self.assertNotEqual(codigo, 0)
                self.assertIn(trecho, saida)


def rodar_ciclo(*argumentos):
    with tempfile.TemporaryDirectory() as pasta:
        erro = io.StringIO()
        with contextlib.redirect_stderr(erro), contextlib.redirect_stdout(io.StringIO()):
            codigo = ciclo.principal([*argumentos, "--sem-png", "--saida", pasta])
        manifesto = Path(pasta) / "manifesto.json"
        dados = json.loads(manifesto.read_text(encoding="utf-8")) if manifesto.exists() else None
    return codigo, erro.getvalue(), dados


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestCicloPecasEMalha(unittest.TestCase):
    def test_manifesto_registra_pecas_e_arestas(self):
        codigo, _, dados = rodar_ciclo("calibracao_folga")
        self.assertEqual(codigo, ciclo.OK)
        for parte in dados[-1]["partes"]:
            self.assertEqual((parte["componentes"], parte["arestas_abertas"], parte["arestas_nao_manifold"]), (1, 0, 0))

    def test_letreiro_com_letras_soltas_e_reprovado_pelo_ciclo(self):
        codigo, erros, dados = rodar_ciclo("letreiro_exemplo", "--conjunto", "letras_soltas")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertIn("fundiram", erros)
        self.assertEqual(dados[-1]["partes"][0]["componentes"], 3)

    def test_letreiro_padrao_e_aprovado(self):
        codigo, _, dados = rodar_ciclo("letreiro_exemplo", "--conjunto", "padrao")
        self.assertEqual(codigo, ciclo.OK)
        self.assertEqual(dados[-1]["partes"][0]["componentes"], 1)

    def test_erro_espacamento_invalido_no_letreiro(self):
        codigo, _, _ = rodar_ciclo("letreiro_exemplo", "--conjunto", "espacamento_invalido")
        self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)


if __name__ == "__main__":
    unittest.main()
