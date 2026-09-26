"""Testes de geometria dos módulos de lib/. Usam o OpenSCAD real; ignorados se ele não estiver instalado.

Cada teste renderiza um trecho .scad temporário, lê a caixa envolvente do resumo JSON e o volume do
STL binário, e compara com fórmulas analíticas. Parâmetros inválidos devem falhar no assert do módulo.
"""

import json
import math
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import ciclo  # noqa: E402
import malha  # noqa: E402

CFG = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")
TEM_OPENSCAD = Path(CFG["openscad"]["executavel"]).exists()
LIB = (ciclo.RAIZ / "lib").as_posix()
PI = math.pi
FN = 64  # $fn de lib/padroes.scad
FOLGA = CFG["regras"]["folga_encaixe_mm"]        # folga padrão de encaixe (tipo close na tabela do usuário); os testes acompanham a config
PAREDE = CFG["regras"]["parede_minima_mm"]
# Um círculo com FN lados tem área menor que o círculo ideal por este fator (0,99839 para FN = 64).
FATOR_POLIGONO = FN / (2 * PI) * math.sin(2 * PI / FN)


def renderizar(chamada, incluir=("argola", "texto", "moldura", "standee", "encaixe")):
    """Renderiza `chamada` (código OpenSCAD). Devolve (codigo, texto_saida, medidas, volume)."""
    usos = "\n".join(f"use <{LIB}/{nome}.scad>" for nome in incluir)
    codigo_scad = f"{usos}\ninclude <{LIB}/padroes.scad>\n{chamada}\n"
    with tempfile.TemporaryDirectory() as pasta:
        scad, stl, resumo = Path(pasta) / "t.scad", Path(pasta) / "t.stl", Path(pasta) / "r.json"
        scad.write_text(codigo_scad, encoding="utf-8")
        codigo, texto = ciclo.executar_openscad(CFG, [
            "--backend=manifold", "--export-format", "binstl", "--hardwarnings",
            "--summary", "all", "--summary-file", str(resumo), "-o", str(stl), str(scad)])
        if codigo != 0 or not resumo.exists():
            return codigo, texto, None, None
        medidas = json.loads(resumo.read_text(encoding="utf-8"))["geometry"]["bounding_box"]["size"]
        return codigo, texto, medidas, malha.volume_do_stl(stl)


def proximo(teste, obtido, esperado, tolerancia_rel=0.005):
    teste.assertAlmostEqual(obtido / esperado, 1.0, delta=tolerancia_rel,
                            msg=f"obtido {obtido:.3f}, esperado {esperado:.3f}")


class Base(unittest.TestCase):
    def falha_com(self, chamada, trecho):
        codigo, texto, _, _ = renderizar(chamada)
        self.assertNotEqual(codigo, 0, "deveria reprovar")
        self.assertIn(trecho, texto)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestPadroes(unittest.TestCase):
    def test_padroes_scad_coincidem_com_a_configuracao(self):
        texto = (ciclo.RAIZ / "lib" / "padroes.scad").read_text(encoding="utf-8")
        valores = {n: float(v) for n, v in re.findall(r"^(\w+)\s*=\s*([0-9.]+)\s*;", texto, re.M)}
        r = CFG["regras"]
        self.assertEqual(valores["parede_minima"], r["parede_minima_mm"])
        self.assertEqual(valores["folga_furo"], r["folga_furo_mm"])
        self.assertEqual(valores["folga_encaixe"], r["folga_encaixe_mm"])
        self.assertEqual(valores["angulo_balanco_max"], r["angulo_balanco_max_graus"])
        for tipo, valor in r["folgas_encaixe_mm"].items():
            self.assertEqual(valores[f"folga_{tipo}"], valor, tipo)
        self.assertEqual(valores["folga_furo"], r["folgas_encaixe_mm"]["close"])       # folga de furo e de encaixe valem o tipo close
        self.assertEqual(valores["folga_encaixe"], r["folgas_encaixe_mm"]["close"])


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestFolgaPorTipo(Base):
    def test_cada_tipo_devolve_o_valor_da_tabela(self):
        for tipo, valor in CFG["regras"]["folgas_encaixe_mm"].items():
            with self.subTest(tipo=tipo):
                codigo, texto, medidas, _ = renderizar(f'cube([10 + folga_do_tipo("{tipo}"), 1, 1]);')
                self.assertEqual(codigo, 0, texto)
                self.assertAlmostEqual(medidas[0], 10 + valor, places=3)

    def test_tipo_desconhecido_interrompe_com_mensagem_clara(self):
        self.falha_com('cube([10 + folga_do_tipo("frouxo"), 1, 1]);', "tipo de encaixe desconhecido")

    def test_tipo_vazio_e_numero_tambem_interrompem(self):
        self.falha_com('cube([10 + folga_do_tipo(""), 1, 1]);', "tipo de encaixe desconhecido")
        self.falha_com('cube([10 + folga_do_tipo(3), 1, 1]);', "tipo de encaixe desconhecido")


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestTexto(Base):
    def test_altura_do_relevo_define_a_altura_da_peca(self):
        codigo, _, medidas, _ = renderizar('texto_relevo("AB", 10, 1.5);')
        self.assertEqual(codigo, 0)
        self.assertAlmostEqual(medidas[2], 1.5, places=3)

    def test_erro_texto_vazio(self):
        self.falha_com('texto_relevo("", 10, 1);', "texto vazio")

    def test_erro_altura_zero(self):
        self.falha_com('texto_relevo("A", 10, 0);', "altura do relevo")

    def test_erro_tamanho_negativo(self):
        self.falha_com('texto_relevo("A", -5, 1);', "tamanho do texto")


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestArgola(Base):
    def test_medidas_e_volume(self):
        codigo, _, medidas, volume = renderizar("argola_chaveiro(12, 5, 3);")
        self.assertEqual(codigo, 0)
        for obtido, esperado in zip(medidas, [12, 12, 3]):
            self.assertAlmostEqual(obtido, esperado, places=2)
        proximo(self, volume, PI / 4 * (12 ** 2 - 5 ** 2) * 3)

    def test_borda_parede_exatamente_no_minimo_e_aceita(self):
        codigo, _, _, _ = renderizar("argola_chaveiro(12, 9.6, 3);")  # parede = 1,2 mm
        self.assertEqual(codigo, 0)

    def test_erro_parede_abaixo_do_minimo(self):
        self.falha_com("argola_chaveiro(12, 9.7, 3);", "parede da argola")   # parede = 1,15 mm

    def test_erro_furo_maior_que_o_externo(self):
        self.falha_com("argola_chaveiro(5, 8, 3);", "diâmetro externo")

    def test_erro_espessura_abaixo_do_minimo(self):
        self.falha_com("argola_chaveiro(12, 5, 1);", "espessura da argola")


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestMoldura(Base):
    def volume_esperado(self, chanfro_zero=True):
        externo = 72 * 52 - (4 - PI) * 3 ** 2        # cantos arredondados de raio 3
        return 5 * externo - 5 * (60 * 40) - 2.5 * (64 * 44 - 60 * 40)

    def test_medidas_e_volume_sem_chanfro(self):
        codigo, _, medidas, volume = renderizar("moldura(chanfro = 0);")
        self.assertEqual(codigo, 0)
        for obtido, esperado in zip(medidas, [72, 52, 5]):
            self.assertAlmostEqual(obtido, esperado, places=2)
        proximo(self, volume, self.volume_esperado())

    def test_chanfro_reduz_o_volume_sem_mudar_as_medidas(self):
        _, _, med0, vol0 = renderizar("moldura(chanfro = 0);")
        _, _, med1, vol1 = renderizar("moldura(chanfro = 0.6);")
        self.assertEqual([round(m, 2) for m in med0], [round(m, 2) for m in med1])
        self.assertLess(vol1, vol0)

    def test_borda_parede_frontal_exatamente_no_minimo_e_aceita(self):
        codigo, _, _, _ = renderizar("moldura(espessura = 5, rebaixo = 3.8);")   # 1,2 mm
        self.assertEqual(codigo, 0)

    def test_erro_parede_frontal_abaixo_do_minimo(self):
        self.falha_com("moldura(espessura = 5, rebaixo = 4);", "parede frontal")

    def test_erro_apoio_abaixo_do_minimo(self):
        self.falha_com("moldura(apoio = 1);", "apoio")

    def test_erro_borda_abaixo_do_minimo(self):
        self.falha_com("moldura(borda = 1);", "borda de")

    def test_erro_abertura_invalida(self):
        self.falha_com("moldura(abertura = [0, 40]);", "abertura")


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestStandee(Base):
    def test_medidas_e_volume_sem_chanfro(self):
        codigo, _, medidas, volume = renderizar("base_standee(chanfro = 0);")
        self.assertEqual(codigo, 0)
        for obtido, esperado in zip(medidas, [70, 20, 10]):
            self.assertAlmostEqual(obtido, esperado, places=2)
        proximo(self, volume, 70 * 20 * 10 - (60 + FOLGA) * (3 + FOLGA) * 6, 0.0005)

    def test_chanfro_reduz_o_volume(self):
        _, _, _, v0 = renderizar("base_standee(chanfro = 0);")
        _, _, _, v1 = renderizar("base_standee(chanfro = 1);")
        self.assertLess(v1, v0)

    def test_borda_largura_um_centesimo_acima_do_minimo_e_aceita(self):
        minimo = 60 + FOLGA + 2 * PAREDE                                       # ranhura + folga + duas paredes
        codigo, _, _, _ = renderizar(f"base_standee(largura_base = {minimo + 0.01:.2f});")
        self.assertEqual(codigo, 0)

    def test_erro_largura_um_centesimo_abaixo_do_minimo(self):
        minimo = 60 + FOLGA + 2 * PAREDE
        self.falha_com(f"base_standee(largura_base = {minimo - 0.01:.2f});", "largura da base")

    def test_erro_profundidade_insuficiente(self):
        self.falha_com("base_standee(profundidade_base = 5);", "profundidade da base")

    def test_erro_fundo_sob_a_ranhura(self):
        self.falha_com("base_standee(altura_base = 10, ranhura = 9);", "fundo sob a ranhura")

    def test_erro_folga_negativa(self):
        self.falha_com("base_standee(folga = -0.1);", "folga")


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestEncaixe(Base):
    def test_pino_volume_e_altura(self):
        codigo, _, medidas, volume = renderizar("pino(5, 2.5, 0.6);")
        self.assertEqual(codigo, 0)
        self.assertAlmostEqual(medidas[2], 2.5, places=3)
        tronco = PI * 0.6 / 3 * (2.5 ** 2 + 2.5 * 1.9 + 1.9 ** 2)
        proximo(self, volume, PI * 2.5 ** 2 * 1.9 + tronco)

    def test_soquete_volume_exato(self):
        codigo, _, medidas, volume = renderizar("soquete(5, 2.8, 0.3, 0.6, 0);")
        self.assertEqual(codigo, 0)
        self.assertAlmostEqual(medidas[2], 2.8, places=3)
        r = 2.65                                                       # (5 + 0,3) / 2
        entrada = PI * 0.6 / 3 * (3.25 ** 2 + 3.25 * r + r ** 2)       # chanfro de 0,6 mm por lado: raio 3,25 -> 2,65
        proximo(self, volume, (entrada + PI * r ** 2 * (2.8 - 0.6)) * FATOR_POLIGONO, 0.0002)

    def test_soquete_e_maior_que_o_pino_exatamente_pela_folga(self):
        _, _, pino_med, _ = renderizar("pino(5, 2.5, 0);")
        _, _, soq_med, _ = renderizar("soquete(5, 2.8, 0.3, 0, 0);")
        self.assertAlmostEqual(soq_med[0] - pino_med[0], 0.3, places=3)
        self.assertAlmostEqual(soq_med[1] - pino_med[1], 0.3, places=3)

    def test_borda_folga_zero_e_aceita(self):
        _, _, med, _ = renderizar("soquete(5, 2.8, 0, 0, 0);")
        self.assertAlmostEqual(med[0], 5, places=3)

    def test_erro_pino_fino_demais(self):
        self.falha_com("pino(2, 2.5, 0.3);", "fino demais")

    def test_erro_chanfro_do_pino_grande_demais(self):
        self.falha_com("pino(5, 2.5, 2.6);", "chanfro do pino")

    def test_erro_altura_do_pino_menor_que_o_chanfro(self):
        self.falha_com("pino(5, 0.5, 0.6);", "altura do pino")

    def test_erro_folga_negativa_no_soquete(self):
        self.falha_com("soquete(5, 2.8, -0.1);", "folga")

    def test_erro_profundidade_menor_que_o_chanfro(self):
        self.falha_com("soquete(5, 0.5, 0.3, 0.6);", "profundidade do soquete")


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestPlacaDividida(unittest.TestCase):
    def test_volume_montado_e_coerente_com_a_placa_cheia(self):
        """montado = placa cheia (300x50x8) - (vazio dos soquetes - volume dos pinos)."""
        with tempfile.TemporaryDirectory() as pasta:
            with __import__("contextlib").redirect_stderr(__import__("io").StringIO()), \
                 __import__("contextlib").redirect_stdout(__import__("io").StringIO()):
                codigo = ciclo.principal(["placa_dividida", "--sem-png", "--saida", pasta])
            manifesto = json.loads((Path(pasta) / "manifesto.json").read_text(encoding="utf-8"))
        self.assertEqual(codigo, ciclo.OK)
        volumes = {p["parte"]: p["volume_mm3"] for p in manifesto[-1]["partes"]}
        tronco = lambda h, r1, r2: PI * h / 3 * (r1 ** 2 + r1 * r2 + r2 ** 2)
        pino = PI * 2.5 ** 2 * 1.9 + tronco(0.6, 2.5, 1.9)
        r_soq = (5 + FOLGA) / 2                                                   # soquete = pino + folga diametral
        soquete = tronco(0.6, r_soq + 0.6, r_soq) + PI * r_soq ** 2 * (2.5 + FOLGA - 0.6)   # profundidade = 2,5 + folga
        esperado = 300 * 50 * 8 - 2 * (soquete - pino) * FATOR_POLIGONO
        proximo(self, volumes["montado"], esperado, 0.00002)   # 0,002%: um soquete com 0,4 mm a mais de fundo reprovaria
        proximo(self, volumes["A"] + volumes["B"], esperado, 0.00002)

    def test_cada_metade_cabe_e_a_montada_nao(self):
        with tempfile.TemporaryDirectory() as pasta:
            import contextlib, io
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                ciclo.principal(["placa_dividida", "--sem-png", "--saida", pasta])
            partes = {p["parte"]: p["medidas_mm"] for p in
                      json.loads((Path(pasta) / "manifesto.json").read_text(encoding="utf-8"))[-1]["partes"]}
        self.assertLessEqual(max(partes["A"]), 180)
        self.assertLessEqual(max(partes["B"]), 180)
        self.assertGreater(max(partes["montado"]), 180)

    def executar(self, *argumentos):
        import contextlib, io
        with tempfile.TemporaryDirectory() as pasta:
            saida_erro = io.StringIO()
            with contextlib.redirect_stderr(saida_erro), contextlib.redirect_stdout(io.StringIO()):
                codigo = ciclo.principal(["placa_dividida", *argumentos, "--sem-png", "--saida", pasta])
            manifesto = Path(pasta) / "manifesto.json"
            dados = json.loads(manifesto.read_text(encoding="utf-8")) if manifesto.exists() else None
        return codigo, saida_erro.getvalue(), dados

    def test_metades_como_impressas_nao_tem_balanco(self):
        codigo, _, dados = self.executar()
        self.assertEqual(codigo, ciclo.OK)
        balanco = {p["parte"]: p["balanco_mm2"] for p in dados[-1]["partes"]}
        self.assertEqual(balanco["A"], 0.0)
        self.assertEqual(balanco["B"], 0.0)

    def test_metade_b_sem_virar_pede_suporte_e_e_reprovada(self):
        """Sem virar, os soquetes ficam como cavidades suspensas: a verificação de balanço deve acusar."""
        codigo, erros, dados = self.executar("--conjunto", "b_sem_virar")
        self.assertEqual(codigo, ciclo.REPROVADO)
        self.assertIn("faces suspensas", erros)
        balanco = {p["parte"]: p["balanco_mm2"] for p in dados[-1]["partes"]}
        self.assertGreater(balanco["B"], 1.0)
        self.assertEqual(balanco["A"], 0.0)

    def test_erros_de_parametro_sao_barrados(self):
        import contextlib, io
        for conjunto in ("aba_curta", "metade_grande", "pinos_juntos", "soquete_fundo"):
            with self.subTest(conjunto=conjunto), tempfile.TemporaryDirectory() as pasta:
                with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                    codigo = ciclo.principal(["placa_dividida", "--conjunto", conjunto, "--sem-png", "--saida", pasta])
                self.assertEqual(codigo, ciclo.ERRO_OPENSCAD)


if __name__ == "__main__":
    unittest.main()
