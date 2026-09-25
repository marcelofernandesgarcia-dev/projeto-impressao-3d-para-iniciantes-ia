"""Testes da F3: verificação espacial. Cálculos puros sempre; medições com peças sintéticas de resposta conhecida
usam o OpenSCAD real e são ignoradas se ele não estiver instalado."""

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
import espacial  # noqa: E402
import regras  # noqa: E402

CFG = ciclo.carregar_json(ciclo.RAIZ / "config" / "projeto.json")
TEM_OPENSCAD = Path(CFG["openscad"]["executavel"]).exists()

# Caixa aberta em cima: paredes de 2 mm, piso de 2 mm, vão interno de 20 x 20, altura total 12.
CAIXA_ABERTA = "difference(){ cube([24,24,12]); translate([2,2,2]) cube([20,20,11]); }"
# Cavidade totalmente fechada: nada entra nem sai.
CAVIDADE_FECHADA = "difference(){ cube([24,24,14]); translate([2,2,2]) cube([20,20,10]); }"
# Bloco de 18 x 18 x 6 dentro do vão, com 1 mm de folga em X e Y, apoiado no piso.
BLOCO = "translate([3,3,2]) cube([18,18,6]);"
BLOCO_NA_PAREDE = "translate([1,3,2]) cube([18,18,6]);"


class TestPrimeiraColisao(unittest.TestCase):
    def test_acha_o_primeiro_passo(self):
        for alvo in (1, 2, 5, 17, 30):
            with self.subTest(alvo=alvo):
                self.assertEqual(espacial.primeira_colisao(lambda k, a=alvo: k >= a, 30), alvo)

    def test_sem_colisao(self):
        self.assertIsNone(espacial.primeira_colisao(lambda k: False, 30))

    def test_n_igual_a_um(self):
        self.assertEqual(espacial.primeira_colisao(lambda k: True, 1), 1)
        self.assertIsNone(espacial.primeira_colisao(lambda k: False, 1))

    def test_n_invalido(self):
        with self.assertRaises(regras.ErroConfiguracao):
            espacial.primeira_colisao(lambda k: True, 0)

    def test_faz_poucas_consultas(self):
        chamadas = []
        espacial.primeira_colisao(lambda k: chamadas.append(k) or k >= 37, 100)
        self.assertLessEqual(len(chamadas), 9)   # 1 + log2(100)


class TestEmpilhamento(unittest.TestCase):
    CADEIA = [{"nome": "vão", "nominal": 84.8, "tol": 0.2, "sinal": 1},
              {"nome": "celular", "nominal": 82.8, "tol": 0.5, "sinal": -1}]

    def test_pior_caso(self):
        minima, maxima = espacial.folga_pior_caso(self.CADEIA)
        self.assertAlmostEqual(minima, 1.3)
        self.assertAlmostEqual(maxima, 2.7)

    def test_aprova_e_reprova(self):
        self.assertTrue(espacial.avaliar_empilhamento(self.CADEIA, 1.3).ok)      # igualdade é aceita
        self.assertFalse(espacial.avaliar_empilhamento(self.CADEIA, 1.4).ok)

    def test_celular_maior_que_o_vao_reprova(self):
        apertado = [{"nome": "vão", "nominal": 82, "tol": 0.2, "sinal": 1}, {"nome": "c", "nominal": 82.8, "tol": 0.1, "sinal": -1}]
        r = espacial.avaliar_empilhamento(apertado, 0)
        self.assertFalse(r.ok)
        self.assertIn("pior caso", r.mensagem)

    def test_cadeia_invalida(self):
        for ruim in (None, [], [self.CADEIA[0]], [{"nominal": 1, "tol": 0, "sinal": 2}, self.CADEIA[1]],
                     [{"nominal": "1", "tol": 0, "sinal": 1}, self.CADEIA[1]],
                     [{"nominal": 1, "tol": -1, "sinal": 1}, self.CADEIA[1]], [5, 6]):
            with self.subTest(ruim=str(ruim)[:60]):
                with self.assertRaises(regras.ErroConfiguracao):
                    espacial.folga_pior_caso(ruim)


class TestAvaliacoes(unittest.TestCase):
    def modos(self, **livres):
        m = {d: 0.0 for d in espacial.DIRECOES}
        m.update({b: False for b in espacial.BASCULAMENTOS})
        m.update(livres)
        return m

    def test_retencao_total(self):
        self.assertTrue(espacial.avaliar_retencao(self.modos(), []).ok)

    def test_modo_livre_indevido_reprova_e_lista(self):
        r = espacial.avaliar_retencao(self.modos(**{"+Z": None, "L-Y": True}), ["+Y"])
        self.assertFalse(r.ok)
        self.assertIn("+Z", r.mensagem)
        self.assertIn("L-Y", r.mensagem)

    def test_modo_livre_permitido_passa(self):
        r = espacial.avaliar_retencao(self.modos(**{"+Y": None}), ["+Y"])
        self.assertTrue(r.ok)
        self.assertIn("+Y", r.mensagem)

    def test_distancia_zero_e_bloqueado_nao_livre(self):
        self.assertTrue(espacial.avaliar_retencao(self.modos(**{"-Z": 0.0}), []).ok)

    def test_modos_faltando_ou_permitidos_desconhecidos(self):
        incompleto = self.modos()
        del incompleto["+X"]
        with self.assertRaises(regras.ErroConfiguracao):
            espacial.avaliar_retencao(incompleto, [])
        with self.assertRaises(regras.ErroConfiguracao):
            espacial.avaliar_retencao(self.modos(), ["cima"])

    def test_folga(self):
        self.assertTrue(espacial.avaliar_folga({"+X": 1.0, "-X": 1.0}, 0.5).ok)
        self.assertTrue(espacial.avaliar_folga({"+X": 0.5}, 0.5).ok)                # igualdade aceita
        self.assertTrue(espacial.avaliar_folga({"+X": None}, 0.5).ok)               # livre até o limite
        r = espacial.avaliar_folga({"+X": 0.25, "-X": 2}, 0.5)
        self.assertFalse(r.ok)
        self.assertIn("+X", r.mensagem)

    def test_interferencia_e_zonas(self):
        self.assertTrue(espacial.avaliar_interferencia(0.0, 1).ok)
        self.assertTrue(espacial.avaliar_interferencia(1.0, 1).ok)
        self.assertFalse(espacial.avaliar_interferencia(1.01, 1).ok)
        self.assertTrue(espacial.avaliar_zonas({"camera": 0.0}, 1).ok)
        r = espacial.avaliar_zonas({"camera": 0.0, "usb": 12.0}, 1)
        self.assertFalse(r.ok)
        self.assertIn("usb", r.mensagem)

    def test_maturidade_sustentada(self):
        estados = {"R1": "verificado", "R2": "pendente"}
        metodos = {"R1": "analise", "R2": "teste"}
        self.assertTrue(espacial.maturidade_sustentada("M2", {"R1": "reprovado"}, {"R1": "analise"}).ok)   # M2 não exige
        self.assertTrue(espacial.maturidade_sustentada("M3", estados, metodos).ok)     # M3: só os automáticos
        self.assertFalse(espacial.maturidade_sustentada("M4", estados, metodos).ok)    # M4: todos
        r = espacial.maturidade_sustentada("M3", {"R1": "reprovado"}, {"R1": "analise"})
        self.assertFalse(r.ok)
        self.assertIn("R1", r.mensagem)
        self.assertFalse(espacial.maturidade_sustentada("M3", {"R1": "erro"}, {"R1": "analise"}).ok)


class TestMotorComExecutorFalso(unittest.TestCase):
    """A regra de segurança: erro do OpenSCAD nunca pode virar 'sem colisão'."""

    def motor(self, resposta):
        return espacial.Motor(lambda argumentos: resposta, tolerancia_mm3=1.0)

    def test_interseccao_vazia_declarada_vale_zero(self):
        self.assertEqual(self.motor((1, "Current top level object is empty.")).volume("cube(1);"), 0.0)

    def test_falhas_nunca_viram_zero(self):
        casos = [
            (1, "WARNING: Can't open import file 'x.stl', import() at line 1\nCurrent top level object is empty."),
            (1, "ERROR: Parser error: syntax error in file c.scad, line 3"),
            (0, "WARNING: Can't open include file 'nao_existe.scad'."),
            (1, "algo estranho sem explicação"),
            (0, ""),                                   # código 0 mas nenhum arquivo e nenhuma frase de vazio
        ]
        for codigo, texto in casos:
            with self.subTest(texto=texto[:50]):
                with self.assertRaises(espacial.ErroEspacial):
                    self.motor((codigo, texto)).volume("cube(1);")

    def test_tolerancia_negativa(self):
        with self.assertRaises(regras.ErroConfiguracao):
            espacial.Motor(lambda a: (0, ""), tolerancia_mm3=-1)

    def test_cena_de_interseccao_tem_todas_as_copias(self):
        cena = espacial.cena_interseccao("a.stl", "b.stl", [espacial.t_translacao("+X", i) for i in range(3)])
        self.assertEqual(cena.count('import("'), 4)      # a peça e 3 cópias
        self.assertIn("intersection()", cena)
        self.assertIn("translate([2.0,0.0,0.0])", cena)

    def test_basculamento_desconhecido_e_direcao_desconhecida(self):
        with self.assertRaises(regras.ErroConfiguracao):
            espacial.t_basculamento("L+Z", 5, ((0, 0, 0), (1, 1, 1)))
        with self.assertRaises(regras.ErroConfiguracao):
            espacial.distancia_livre(self.motor((0, "")), "a", "b", "cima", 10, 1)

    def test_passo_e_limite_invalidos(self):
        for limite, passo in ((0, 1), (10, 0), (-1, 1), (10, -1)):
            with self.subTest(limite=limite, passo=passo):
                with self.assertRaises(regras.ErroConfiguracao):
                    espacial.distancia_livre(self.motor((0, "")), "a", "b", "+X", limite, passo)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestMedicoesReais(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.pasta = Path(cls.tmp.name)
        cls.executar = staticmethod(lambda argumentos: ciclo.executar_openscad(CFG, argumentos))
        cls.motor = espacial.Motor(cls.executar, tolerancia_mm3=1.0, pasta=cls.pasta / "cenas")
        (cls.pasta / "cenas").mkdir()
        cls.caixa_aberta = cls.gerar("caixa_aberta", CAIXA_ABERTA)
        cls.fechada = cls.gerar("cavidade_fechada", CAVIDADE_FECHADA)
        cls.bloco = cls.gerar("bloco", BLOCO)
        cls.bloco_na_parede = cls.gerar("bloco_na_parede", BLOCO_NA_PAREDE)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    @classmethod
    def gerar(cls, nome, scad_texto):
        scad = cls.pasta / f"{nome}.scad"
        stl = cls.pasta / f"{nome}.stl"
        scad.write_text(scad_texto, encoding="utf-8")
        codigo, texto = ciclo.executar_openscad(CFG, ["--backend=manifold", "--export-format", "binstl", "-o", str(stl), str(scad)])
        assert codigo == 0 and stl.exists(), texto
        return stl

    def test_autoteste_da_peca_passa(self):
        self.assertGreater(self.motor.autoteste(self.caixa_aberta), 100)

    def test_distancias_na_caixa_aberta(self):
        d = {dir_: espacial.distancia_livre(self.motor, self.caixa_aberta, self.bloco, dir_, 30, 1.0) for dir_ in espacial.DIRECOES}
        self.assertEqual(d["+X"], 1.0)
        self.assertEqual(d["-X"], 1.0)
        self.assertEqual(d["+Y"], 1.0)
        self.assertEqual(d["-Y"], 1.0)
        self.assertEqual(d["-Z"], 0.0)          # apoiado no piso
        self.assertIsNone(d["+Z"])              # caixa aberta: sai por cima

    def test_passo_fino_mede_folga_com_mais_precisao(self):
        self.assertEqual(espacial.distancia_livre(self.motor, self.caixa_aberta, self.bloco, "+X", 5, 0.25), 1.0)

    def test_cavidade_fechada_retem_em_todos_os_modos(self):
        modos = {d: espacial.distancia_livre(self.motor, self.fechada, self.bloco, d, 30, 1.0) for d in espacial.DIRECOES}
        for b in espacial.BASCULAMENTOS:
            modos[b] = espacial.basculamento_livre(self.motor, self.fechada, self.bloco, b, 15)
        self.assertTrue(espacial.avaliar_retencao(modos, []).ok, modos)

    def test_caixa_aberta_deixa_sair_por_cima_e_por_tombamento(self):
        modos = {d: espacial.distancia_livre(self.motor, self.caixa_aberta, self.bloco, d, 30, 1.0) for d in espacial.DIRECOES}
        for b in espacial.BASCULAMENTOS:
            modos[b] = espacial.basculamento_livre(self.motor, self.caixa_aberta, self.bloco, b, 15)
        r = espacial.avaliar_retencao(modos, [])
        self.assertFalse(r.ok)
        self.assertIn("+Z", r.mensagem)

    def test_interferencia(self):
        self.assertEqual(espacial.volume_interseccao(self.motor, self.caixa_aberta, self.bloco), 0.0)
        self.assertAlmostEqual(espacial.volume_interseccao(self.motor, self.caixa_aberta, self.bloco_na_parede), 1 * 18 * 6, places=3)

    def test_componente_ja_interferindo_tem_distancia_zero(self):
        self.assertEqual(espacial.distancia_livre(self.motor, self.caixa_aberta, self.bloco_na_parede, "+X", 10, 1.0), 0.0)

    def test_zona_livre(self):
        # zona relativa ao canto mínimo do bloco (3, 3, 2): dentro do vão, vazia; e outra dentro da parede
        self.assertEqual(espacial.volume_na_zona(self.motor, self.caixa_aberta, self.bloco, [0, 0, 0, 5, 5, 3]), 0.0)
        self.assertGreater(espacial.volume_na_zona(self.motor, self.caixa_aberta, self.bloco, [-3, 0, 0, -1, 5, 3]), 1.0)

    def test_sentinela_pega_cena_quebrada(self):
        motor = espacial.Motor(self.executar, tolerancia_mm3=1.0, pasta=self.pasta / "cenas")
        with self.assertRaises(espacial.ErroEspacial):
            motor.autoteste(self.pasta / "nao_existe.stl")

    def test_verificar_requisitos_ponta_a_ponta(self):
        partes = {"caixa": self.caixa_aberta, "bloco": self.bloco, "bloco_ruim": self.bloco_na_parede}
        base = {"tipo": "espacial", "natureza_criterio": "decisao_do_usuario", "fonte": "teste"}
        reqs = [
            {**base, "id": "R1", "texto": "O bloco deve ficar retido.", "metodo": "analise", "criterio": "retido em todos os modos",
             "verificacao": {"tipo": "retencao", "peca": "caixa", "componente": "bloco", "limite_mm": 20, "passo_mm": 1,
                             "modos_livres_permitidos": []}},
            {**base, "id": "R2", "texto": "O bloco deve ter folga lateral.", "metodo": "analise", "criterio": "0,5 mm em +X e -X",
             "verificacao": {"tipo": "folga_minima", "peca": "caixa", "componente": "bloco", "direcao": ["+X", "-X"],
                             "minimo_mm": 0.5, "passo_mm": 0.5}},
            {**base, "id": "R3", "texto": "O bloco deve caber sem interferência.", "metodo": "analise", "criterio": "até 1 mm3",
             "verificacao": {"tipo": "interferencia", "a": "caixa", "b": "bloco", "maximo_mm3": 1}},
            {**base, "id": "R4", "texto": "O bloco ruim deve caber sem interferência.", "metodo": "analise", "criterio": "até 1 mm3",
             "verificacao": {"tipo": "interferencia", "a": "caixa", "b": "bloco_ruim", "maximo_mm3": 1}},
            {**base, "id": "R5", "texto": "O bloco deve ficar retido por uma parte inexistente.", "metodo": "analise",
             "criterio": "qualquer", "verificacao": {"tipo": "interferencia", "a": "caixa", "b": "fantasma", "maximo_mm3": 1}},
            {**base, "id": "R6", "texto": "A peça deve suportar 60 graus C por 1 hora.", "metodo": "teste", "criterio": "60 graus C, 1 h",
             "estado_manual": "pendente"},
            {**base, "id": "R7", "texto": "O bloco deve ter passo fino demais? não: passo grande demais.", "metodo": "analise",
             "criterio": "0,5 mm", "verificacao": {"tipo": "folga_minima", "peca": "caixa", "componente": "bloco", "direcao": "+X",
                                                     "minimo_mm": 0.5, "passo_mm": 5}},
            {**base, "id": "R8", "texto": "As zonas devem ficar livres.", "metodo": "analise", "criterio": "zonas sem invasão",
             "verificacao": {"tipo": "zona_livre", "peca": "caixa", "referencia": "bloco",
                             "zonas": [{"nome": "camera", "estado": "pendente", "motivo": "sem posição"},
                                       {"nome": "livre", "caixa": [0, 0, 0, 5, 5, 3]}]}},
        ]
        res = {r["id"]: r for r in espacial.verificar_requisitos(reqs, partes, self.motor)}
        # R1 reprova porque a caixa é aberta em cima (a cavidade fechada é testada à parte)
        self.assertEqual(res["R1"]["estado"], "reprovado")
        self.assertEqual(res["R2"]["estado"], "verificado")
        self.assertEqual(res["R3"]["estado"], "verificado")
        self.assertEqual(res["R4"]["estado"], "reprovado")
        self.assertEqual(res["R5"]["estado"], "erro")
        self.assertIn("fantasma", res["R5"]["mensagem"])
        self.assertEqual(res["R6"]["estado"], "pendente")
        self.assertEqual(res["R7"]["estado"], "erro")
        self.assertIn("passo_mm", res["R7"]["mensagem"])
        self.assertEqual(res["R8"]["estado"], "pendente")
        falhas = espacial.falhas_dos_requisitos(list(res.values()))
        self.assertEqual(sorted(f[:4] for f in falhas), ["[R1]", "[R4]", "[R5]", "[R7]"])


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestToleranciaDeContatoFino(unittest.TestCase):
    """Lição de 24/09/2026: com tolerância de 1 mm3 um contato fino ao longo de 100 mm passava despercebido."""

    def test_contato_fino_e_percebido_com_a_tolerancia_do_projeto(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            stl = pasta / "barra.stl"
            (pasta / "barra.scad").write_text("cube([100,10,10]);", encoding="utf-8")
            codigo, texto = ciclo.executar_openscad(CFG, ["--backend=manifold", "--export-format", "binstl",
                                                          "-o", str(stl), str(pasta / "barra.scad")])
            self.assertEqual(codigo, 0, texto)
            cena = espacial.cena_interseccao(stl, stl, ["translate([99.995,0,0])"])   # encosta só na ponta: 0,005 mm x 10 x 10 = 0,5 mm3
            grosseiro = espacial.Motor(lambda a: ciclo.executar_openscad(CFG, a), 1.0, pasta=pasta / "g")
            do_projeto = espacial.Motor(lambda a: ciclo.executar_openscad(CFG, a), CFG["espacial"]["tolerancia_interseccao_mm3"],
                                        pasta=pasta / "p")
            (pasta / "g").mkdir()
            (pasta / "p").mkdir()
            self.assertFalse(grosseiro.toca(cena))     # a tolerância de 1 mm3 não vê
            self.assertTrue(do_projeto.toca(cena))     # a do projeto vê

    def test_tolerancia_do_projeto_e_pequena(self):
        self.assertLessEqual(CFG["espacial"]["tolerancia_interseccao_mm3"], 0.05)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestCicloDoSuporteV2(unittest.TestCase):
    def test_v2_prende_o_celular_e_os_requisitos_automaticos_passam(self):
        with tempfile.TemporaryDirectory() as pasta:
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                codigo = ciclo.principal(["suporte_celular_moto_v2", "--sem-png", "--saida", pasta])
            manifesto = json.loads((Path(pasta) / "manifesto.json").read_text(encoding="utf-8"))[-1]
        self.assertEqual(codigo, ciclo.OK, manifesto["falhas"])
        estados = {r["id"]: r["estado"] for r in manifesto["requisitos"]}
        for automatico in ("R1", "R3", "R4", "R6", "R7", "R8", "R11"):
            self.assertEqual(estados[automatico], "verificado", automatico)
        for pendente in ("R2", "R5", "R9", "R10"):
            self.assertEqual(estados[pendente], "pendente", pendente)
        self.assertEqual((manifesto["meta"]["maturidade"], manifesto["meta"]["criticidade"]), ("M2", "C3"))
        medidas = {p["parte"]: p["medidas_mm"] for p in manifesto["partes"]}
        self.assertLessEqual(medidas["berco"][1], 180)          # cabe na mesa da A1 mini
        self.assertEqual(medidas["berco"][0], 89.6)

    def test_v2_sem_a_trava_o_celular_sai_pela_extremidade(self):
        # Sem o parafuso instalado, o berço deixa o celular sair por +Y (é o caminho de inserção): a verificação
        # precisa perceber isso, senão a trava seria decorativa.
        with tempfile.TemporaryDirectory() as pasta:
            saida = Path(pasta)
            argumentos = ["--backend=manifold", "--export-format", "binstl"]
            for parte in ("berco", "maquete_celular"):
                codigo, texto = ciclo.executar_openscad(CFG, [*argumentos, "-D", f'parte="{parte}"', "-o", str(saida / f"{parte}.stl"),
                                                              str(ciclo.RAIZ / "modelos" / "suporte_celular_moto_v2.scad")])
                self.assertEqual(codigo, 0, texto)
            (saida / "cenas").mkdir()
            motor = espacial.Motor(lambda a: ciclo.executar_openscad(CFG, a), CFG["espacial"]["tolerancia_interseccao_mm3"], pasta=saida / "cenas")
            livre = espacial.distancia_livre(motor, saida / "berco.stl", saida / "maquete_celular.stl", "+Y", 30, 1.0)
            self.assertIsNone(livre)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestCicloDoSuporte(unittest.TestCase):
    def test_suporte_atual_reprova_em_retencao_e_o_resto_confere(self):
        with tempfile.TemporaryDirectory() as pasta:
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                codigo = ciclo.principal(["suporte_celular_moto", "--sem-png", "--saida", pasta])
            manifesto = json.loads((Path(pasta) / "manifesto.json").read_text(encoding="utf-8"))[-1]
        self.assertEqual(codigo, ciclo.REPROVADO)
        estados = {r["id"]: r["estado"] for r in manifesto["requisitos"]}
        self.assertEqual(estados["R1"], "reprovado")           # o suporte atual não prende o celular
        self.assertEqual(estados["R3"], "verificado")
        self.assertEqual(estados["R4"], "verificado")
        self.assertEqual(estados["R6"], "verificado")
        self.assertEqual(estados["R7"], "verificado")
        for pendente in ("R2", "R5", "R8", "R9"):
            self.assertEqual(estados[pendente], "pendente")
        self.assertTrue(any("R1" in f for f in manifesto["falhas"]))
        self.assertEqual(manifesto["meta"]["maturidade"], "M2")


if __name__ == "__main__":
    unittest.main()
