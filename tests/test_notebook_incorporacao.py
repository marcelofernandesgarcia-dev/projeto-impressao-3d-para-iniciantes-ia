"""Testes da incorporação do notebook Fronteiras (plano de 26/09/2026): relatório de falha, regras, lições e prancha invertida."""

import contextlib
import io
import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SK = RAIZ / ".claude" / "skills"
sys.path.insert(0, str(SK / "ideia-para-peca-3d" / "scripts"))
sys.path.insert(0, os.path.dirname(__file__))

import prancha_comparativa as p  # noqa: E402
from test_prancha import escrever  # noqa: E402


def ler(*partes):
    return Path(RAIZ, *partes).read_text(encoding="utf-8")


class TestRelatorioDeFalha(unittest.TestCase):
    def test_modelo_tem_todas_as_secoes_e_a_regra_de_nao_inventar(self):
        t = ler(".claude", "skills", "uso-e-viabilidade-3d", "modelos-de-documento", "relatorio-de-falha.md")
        for titulo in ("## 1. O que aconteceu", "## 2. Condições de impressão", "## 3. Medidas reais", "## 4. Causa provável",
                       "## 5. Correção proposta no código", "## 6. Depois da correção"):
            self.assertIn(titulo, t)
        self.assertIn("não invente resultado de teste", t)
        for tipo in ("press", "close", "slide", "loose"):
            self.assertIn(tipo, t)

    def test_skill_cita_o_relatorio_e_as_novas_regras(self):
        s = ler(".claude", "skills", "uso-e-viabilidade-3d", "SKILL.md")
        self.assertIn("relatorio-de-falha.md", s)
        self.assertIn("Medida padrão de norma ou de fabricante", s)
        self.assertIn("só a partir de M5", s)

    def test_regra_de_publicacao_na_maturidade(self):
        m = ler(".claude", "skills", "uso-e-viabilidade-3d", "referencias", "maturidade.md")
        self.assertIn("nada é publicado abaixo de M5", m)
        self.assertIn("foto do produto real", m)

    def test_parede_modelada_e_perimetros_distintos(self):
        a = ler(".claude", "skills", "uso-e-viabilidade-3d", "referencias", "ajustes-e-tolerancias.md")
        self.assertIn("Parede modelada e perímetros do fatiador", a)
        cfg = json.loads(ler("config", "projeto.json"))
        self.assertIn(f"{cfg['regras']['parede_minima_mm']:g}".replace(".", ","), a)


class TestConvencaoStlE3mf(unittest.TestCase):
    def test_briefing_e_skill_openscad_dizem_a_mesma_convencao(self):
        b = ler(".claude", "skills", "ideia-para-peca-3d", "modelos-de-documento", "briefing.md")
        o = ler(".claude", "skills", "openscad-parametrico", "SKILL.md")
        self.assertIn("3MF salvo pelo Bambu Studio", b)
        self.assertIn("salvo pelo Bambu Studio", o)
        self.assertIn("placas_3mf.py", o)
        self.assertTrue((RAIZ / "scripts" / "placas_3mf.py").exists())


class TestLicoes(unittest.TestCase):
    def test_catalogo_traz_as_tres_licoes(self):
        c = ler(".claude", "skills", "ideia-para-peca-3d", "referencias", "catalogo-problemas.md")
        for trecho in ("funil em PETG", "3MF de outra origem", "parede modelada com perímetros"):
            self.assertIn(trecho, c)
        linhas = [l for l in c.splitlines() if l.startswith("|") and ("funil" in l or "3MF de outra" in l or "perímetros" in l)]
        for linha in linhas:
            self.assertGreaterEqual(linha.count("|"), 5, linha)                # cinco colunas: sintoma, causa, solução, origem

    def test_banco_do_ebook_ganhou_as_duas_licoes_com_os_quatro_campos(self):
        d = json.loads(ler("ebook", "erros.json"))
        titulos = [e["titulo"] for e in d]
        for t in ("Peça quebrou ao remover o suporte (funil em PETG)", "3MF gerado fora do Bambu Studio abre só com a geometria"):
            self.assertIn(t, titulos)
        for e in d:
            for campo in ("titulo", "o_que_deu_errado", "causa", "correcao", "fonte_arquivo"):
                self.assertTrue(e.get(campo), (e.get("titulo"), campo))
            self.assertTrue((RAIZ / e["fonte_arquivo"]).exists(), e["fonte_arquivo"])


class TestPranchaInvertida(unittest.TestCase):
    REF = [("data:image/png;base64,AAAA", "Referência")]
    MOD = [("data:image/png;base64,BBBB", "Modelo")]

    def test_invertida_gira_as_imagens_e_avisa(self):
        html = p.montar_prancha("T", self.REF, self.MOD, invertida=True)
        self.assertIn('<body class="inv">', html)
        self.assertIn("body.inv img{transform:rotate(180deg)}", html)
        self.assertIn("espaço negativo", html)

    def test_padrao_nao_gira(self):
        html = p.montar_prancha("T", self.REF, self.MOD)
        self.assertIn("<body>", html)
        self.assertNotIn("espaço negativo", html)
        self.assertNotIn('class="inv"', html)

    def test_linha_de_comando_com_a_opcao(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref = escrever(tmp, "r.png")
            destino = Path(tmp) / "inv.html"
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                codigo = p.principal(["--ref", str(ref), "--legenda-ref", "a", "--modelo", str(ref), "--legenda-modelo", "b",
                                      "--titulo", "T", "--invertida", "--saida", str(destino)])
            self.assertEqual(codigo, 0)
            self.assertIn('<body class="inv">', destino.read_text(encoding="utf-8"))

    def test_checklist_explica_os_tres_exercicios_e_a_opcao(self):
        c = ler(".claude", "skills", "ideia-para-peca-3d", "referencias", "checklist-fidelidade.md")
        for trecho in ("--invertida", "De ponta-cabeça", "Espaço negativo", "Contorno cego"):
            self.assertIn(trecho, c)
        self.assertIn("aprovada / ajustar", c)                                  # o resultado do checklist continua depois dos exercícios


if __name__ == "__main__":
    unittest.main()
