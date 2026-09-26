"""Testes da skill ideia-para-peca-3d: prancha comparativa e integridade dos arquivos da skill."""

import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SKILL = RAIZ / ".claude" / "skills" / "ideia-para-peca-3d"
sys.path.insert(0, str(SKILL / "scripts"))

import prancha_comparativa as p  # noqa: E402

PNG_MINIMO = bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c63f8cfc0f01f0005000201a5f645400000000049454e44ae426082")


def escrever(pasta, nome, dados=PNG_MINIMO):
    caminho = Path(pasta) / nome
    caminho.write_bytes(dados)
    return caminho


class TestImagens(unittest.TestCase):
    def test_tipo_da_imagem(self):
        self.assertEqual(p.tipo_da_imagem("a.PNG"), "image/png")
        self.assertEqual(p.tipo_da_imagem("a.jpeg"), "image/jpeg")
        for ruim in ("a.pdf", "a.svg", "semextensao"):
            with self.assertRaises(p.ErroPrancha):
                p.tipo_da_imagem(ruim)

    def test_ler_imagem_devolve_data_uri(self):
        with tempfile.TemporaryDirectory() as pasta:
            uri = p.ler_imagem(escrever(pasta, "r.png"))
        self.assertTrue(uri.startswith("data:image/png;base64,"))

    def test_erros_de_arquivo_ausente_vazio_e_grande_demais(self):
        with tempfile.TemporaryDirectory() as pasta:
            with self.assertRaises(p.ErroPrancha):
                p.ler_imagem(Path(pasta) / "nao_existe.png")
            with self.assertRaises(p.ErroPrancha):
                p.ler_imagem(escrever(pasta, "vazio.png", b""))
            grande = escrever(pasta, "grande.png", b"0" * (2 * 1024 * 1024 + 1))
            with self.assertRaises(p.ErroPrancha) as ctx:
                p.ler_imagem(grande, limite_mb=2)
            self.assertIn("limite", str(ctx.exception))


class TestMontagem(unittest.TestCase):
    REF = [("data:image/png;base64,AAAA", "Rascunho do autor")]
    MOD = [("data:image/png;base64,BBBB", "Variante A"), ("data:image/png;base64,CCCC", "Variante B")]

    def test_pagina_tem_referencia_modelos_checklist_e_alt(self):
        pagina = p.montar_prancha("FAMÍLIA", self.REF, self.MOD, data="2026-09-24")
        self.assertIn('alt="Rascunho do autor"', pagina)
        self.assertEqual(pagina.count("<figure"), 3)
        for aspecto in p.ASPECTOS:
            self.assertIn(aspecto, pagina)
        self.assertIn('lang="pt-BR"', pagina)
        self.assertIn("apoio de IA", pagina)

    def test_texto_e_escapado(self):
        pagina = p.montar_prancha('a<b>"c"', [("data:x", "<script>x</script>")], self.MOD)
        self.assertNotIn("<script>x</script>", pagina)
        self.assertIn("&lt;script&gt;", pagina)

    def test_erros_sem_referencia_sem_modelo_ou_sem_legenda(self):
        for refs, mods in (([], self.MOD), (self.REF, []), ([("data:x", "  ")], self.MOD)):
            with self.assertRaises(p.ErroPrancha):
                p.montar_prancha("t", refs, mods)


class TestLinhaDeComando(unittest.TestCase):
    def executar(self, *argv):
        with contextlib.redirect_stderr(io.StringIO()) as erro, contextlib.redirect_stdout(io.StringIO()):
            codigo = p.principal(list(argv))
        return codigo, erro.getvalue()

    def test_gera_arquivo_e_devolve_zero(self):
        with tempfile.TemporaryDirectory() as pasta:
            ref, mod = escrever(pasta, "r.png"), escrever(pasta, "m.png")
            saida = Path(pasta) / "saida" / "p.html"
            codigo, _ = self.executar("--ref", str(ref), "--legenda-ref", "Ref", "--modelo", str(mod),
                                      "--legenda-modelo", "Mod", "--titulo", "T", "--saida", str(saida))
            self.assertEqual(codigo, 0)
            self.assertIn("<figure", saida.read_text(encoding="utf-8"))

    def test_legenda_faltando_e_arquivo_ruim_devolvem_erro_de_uso(self):
        with tempfile.TemporaryDirectory() as pasta:
            ref = escrever(pasta, "r.png")
            codigo, erro = self.executar("--ref", str(ref), "--modelo", str(ref), "--titulo", "T", "--saida", str(Path(pasta) / "x.html"))
            self.assertEqual(codigo, 2)
            self.assertIn("legenda", erro)
            codigo, _ = self.executar("--ref", "nao_existe.png", "--legenda-ref", "a", "--modelo", str(ref),
                                      "--legenda-modelo", "b", "--titulo", "T", "--saida", str(Path(pasta) / "y.html"))
            self.assertEqual(codigo, 2)


class TestSaidaSoHtml(unittest.TestCase):
    def test_saida_png_e_recusada_com_mensagem_clara(self):
        # erro real de 26/09/2026: a prancha foi gravada como .png e era HTML; agora a extensão errada é recusada
        with tempfile.TemporaryDirectory() as pasta:
            ref = escrever(pasta, "r.png")
            destino = Path(pasta) / "prancha.png"
            buf_out, buf_err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(buf_out), contextlib.redirect_stderr(buf_err):
                codigo = p.principal(["--ref", str(ref), "--legenda-ref", "a", "--modelo", str(ref), "--legenda-modelo", "b",
                                      "--titulo", "T", "--saida", str(destino)])
            self.assertEqual(codigo, 2)
            self.assertIn(".html", buf_err.getvalue())
            self.assertFalse(destino.exists())


class TestIntegridadeDaSkill(unittest.TestCase):
    def test_arquivos_previstos_existem(self):
        for relativo in ("SKILL.md", "referencias/catalogo-problemas.md", "referencias/checklist-fidelidade.md",
                         "referencias/cores-e-acabamentos.md", "modelos-de-documento/entendimento.md",
                         "modelos-de-documento/variantes.md", "scripts/prancha_comparativa.py"):
            self.assertTrue((SKILL / relativo).is_file(), relativo)

    def test_skill_md_tem_frontmatter_valido_e_cita_os_arquivos(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(texto.startswith("---\nname: ideia-para-peca-3d\ndescription: "))
        cabecalho = texto.split("---")[1]
        self.assertLess(len(cabecalho), 1200)
        for arquivo in ("catalogo-problemas.md", "checklist-fidelidade.md", "cores-e-acabamentos.md", "entendimento.md",
                        "variantes.md", "prancha_comparativa.py"):
            self.assertIn(arquivo, texto)

    def test_skill_carrega_a_regra_de_uso_pessoal_e_as_protecoes(self):
        texto = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for trecho in ("uso e cunho pessoal", "Imagens de IA e de terceiros são só referência", "Nunca invente",
                       "Informação normativa não localizada", "Plano antes da ação"):
            self.assertIn(trecho, texto)

    def test_catalogo_nao_contem_nomes_de_familia_nem_dado_pessoal(self):
        import re
        for arquivo in SKILL.rglob("*.md"):
            texto = arquivo.read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|[\w.+-]+@[\w-]+\.[\w.-]+", texto), arquivo.name)

    def test_pasta_de_pranchas_esta_no_gitignore(self):
        self.assertIn("stl/pranchas/", (RAIZ / ".gitignore").read_text(encoding="utf-8").splitlines())


if __name__ == "__main__":
    unittest.main()
