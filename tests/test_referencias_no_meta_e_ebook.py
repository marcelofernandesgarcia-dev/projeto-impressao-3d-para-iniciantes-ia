"""Testes da ligação das referências arquivadas com o meta.json dos modelos, com o ciclo e com o banco do ebook."""

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ebook"))

import banco  # noqa: E402
import ciclo  # noqa: E402
import curadoria  # noqa: E402
import importar  # noqa: E402
import regras  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
CFG = ciclo.carregar_json(RAIZ / "config" / "projeto.json")
BASE = {"maturidade": "M1", "criticidade": "C0"}


class TestMetaComReferencias(unittest.TestCase):
    def test_origens_validas_e_ausencia_e_permitida(self):
        for origem in regras.ORIGENS_DA_IDEIA:
            meta = {**BASE, "origem_da_ideia": origem}
            if origem in ("rascunho_do_autor", "imagem_de_ia"):
                meta["referencias"] = ["Nota X"]
            self.assertEqual(regras.normalizar_meta(meta)["origem_da_ideia"], origem)
        self.assertNotIn("origem_da_ideia", regras.normalizar_meta(BASE))

    def test_rascunho_do_autor_e_imagem_de_ia_exigem_referencia_arquivada(self):
        for origem in ("rascunho_do_autor", "imagem_de_ia"):
            for refs in ({}, {"referencias": []}):
                with self.subTest(origem=origem, refs=refs):
                    with self.assertRaises(regras.ErroConfiguracao) as ctx:
                        regras.normalizar_meta({**BASE, "origem_da_ideia": origem, **refs})
                    self.assertIn("arquive", str(ctx.exception))

    def test_valores_invalidos(self):
        for ruim in ({"origem_da_ideia": "achismo"}, {"referencias": "Nota X"}, {"referencias": [1]}, {"referencias": [" "]},
                     {"referencias": [None]}):
            with self.subTest(ruim=ruim):
                with self.assertRaises(regras.ErroConfiguracao):
                    regras.normalizar_meta({**BASE, **ruim})

    def test_ideia_de_descricao_ou_propria_nao_exige_referencia(self):
        for origem in ("descricao", "proprio", "catalogo"):
            regras.normalizar_meta({**BASE, "origem_da_ideia": origem})

    def test_modelos_de_rascunho_do_autor_citam_referencias_arquivadas(self):
        for modelo in ("letreiro_papai", "letreiro_papai_v2", "letreiro_familia"):
            with self.subTest(modelo=modelo):
                meta, veredito = ciclo.verificar_meta(CFG, modelo)
                self.assertEqual(meta["origem_da_ideia"], "rascunho_do_autor")
                self.assertTrue(meta["referencias"])
                self.assertTrue(veredito.ok, veredito.mensagem)

    def test_ciclo_reprova_referencia_que_nao_esta_arquivada(self):
        arquivo = RAIZ / "params" / "zz_referencia_ausente.meta.json"
        arquivo.write_text('{"maturidade": "M1", "criticidade": "C0", "origem_da_ideia": "imagem_de_ia", '
                           '"referencias": ["Nota que nao existe no cofre"]}', encoding="utf-8")
        try:
            meta, veredito = ciclo.verificar_meta(CFG, "zz_referencia_ausente")
        finally:
            arquivo.unlink()
        self.assertFalse(veredito.ok)
        self.assertIn("Nota que nao existe no cofre", veredito.mensagem)
        self.assertIn("scripts/referencias.py", veredito.mensagem)


NOTA = """---
tipo: referencia
status: arquivada
data: 2026-09-24
origem: obra_do_autor
direitos: obra original do usuário
privacidade: local
---
# Rascunho de teste
texto
"""


class TestTabelaReferenciaNoEbook(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cofre = Path(self.tmp.name) / "cofre"
        (self.cofre / "Referências" / "x").mkdir(parents=True)
        self.con = banco.abrir(str(Path(self.tmp.name) / "e.sqlite"))

    def tearDown(self):
        self.con.close()
        self.tmp.cleanup()

    def escrever(self, nome, texto):
        (self.cofre / "Referências" / "x" / nome).write_text(texto, encoding="utf-8")

    def importar(self):
        resumo = {}
        with self.con:
            importar.importar_referencias(self.con, self.cofre, resumo)
        return resumo

    def linhas(self):
        return [tuple(l) for l in self.con.execute("SELECT nota, titulo, origem, data FROM referencia ORDER BY nota").fetchall()]

    def test_importa_so_notas_de_referencia_e_ignora_imagens(self):
        self.escrever("Rascunho.md", NOTA)
        self.escrever("Outra nota.md", "---\ntipo: guia\n---\n# Outra\n")
        (self.cofre / "Referências" / "x" / "foto.png").write_bytes(b"png")
        self.assertEqual(self.importar()["referencias"], 1)
        self.assertEqual(self.linhas(), [("Rascunho", "Rascunho de teste", "obra_do_autor", "2026-09-24")])

    def test_reimportar_nao_duplica_e_atualiza(self):
        self.escrever("Rascunho.md", NOTA)
        self.importar()
        self.escrever("Rascunho.md", NOTA.replace("Rascunho de teste", "Título novo"))
        self.importar()
        self.assertEqual(self.linhas(), [("Rascunho", "Título novo", "obra_do_autor", "2026-09-24")])

    def test_referencia_invalida_e_barrada(self):
        for ruim in (NOTA.replace("origem: obra_do_autor", "origem: qualquer"), NOTA.replace("data: 2026-09-24", "data: ontem"),
                     NOTA.replace("origem: obra_do_autor\n", ""), NOTA.replace("direitos: obra original do usuário\n", "")):
            with self.subTest(ruim=ruim[:60]):
                self.escrever("Ruim.md", ruim)
                with self.assertRaises(curadoria.ErroConteudo):
                    self.importar()
                self.assertEqual(self.linhas(), [])

    def test_o_banco_recusa_origem_fora_da_lista_mesmo_por_sql_direto(self):
        with self.assertRaises(Exception):
            self.con.execute("INSERT INTO referencia (nota, titulo, origem, data, direitos, privacidade, fonte_arquivo) "
                             "VALUES ('a', 'a', 'invalida', '2026-09-24', 'd', 'p', 'f')")

    def test_pasta_sem_referencias_nao_quebra(self):
        vazio = Path(self.tmp.name) / "vazio"
        vazio.mkdir()
        resumo = {}
        importar.importar_referencias(self.con, vazio, resumo)
        self.assertEqual(resumo["referencias"], 0)

    def test_referencias_reais_do_espelho_entram_no_banco(self):
        espelho = RAIZ / "cofre-obsidian"
        notas = [p for p in (espelho / "Referências").rglob("*.md") if "tipo: referencia" in p.read_text(encoding="utf-8").split("\n---")[0]]
        resumo = {}
        with self.con:
            importar.importar_referencias(self.con, espelho, resumo)
        self.assertEqual(resumo["referencias"], len(notas))
        self.assertGreaterEqual(len(notas), 3)


if __name__ == "__main__":
    unittest.main()
