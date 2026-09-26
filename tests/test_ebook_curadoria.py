"""Curadoria dos capítulos do ebook: toda nota importável cai em um capítulo, e o texto integral do guia do usuário fica de fora."""

import json
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ebook"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import conteudo  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
CONFIG = json.loads((RAIZ / "ebook" / "capitulos.json").read_text(encoding="utf-8"))


def notas_importaveis():
    """Arquivos .md que o importador leria (cofre-obsidian/ e docs/), menos os excluídos."""
    achados = []
    for pasta in ("cofre-obsidian", "docs"):
        for arq in (RAIZ / pasta).rglob("*.md"):
            relativo = arq.relative_to(RAIZ).as_posix()
            if any(padrao in relativo for padrao in CONFIG.get("excluir_arquivos", [])):
                continue
            achados.append(relativo)
    return achados


class TestCuradoria(unittest.TestCase):
    def test_configuracao_de_capitulos_e_valida_e_sem_slug_repetido(self):
        capitulos = conteudo.validar_capitulos(CONFIG["capitulos"])
        slugs = [c["slug"] for c in capitulos]
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertEqual([c["ordem"] for c in capitulos], sorted(c["ordem"] for c in capitulos))
        self.assertGreaterEqual(len(capitulos), 15)

    def test_toda_nota_importavel_cai_em_algum_capitulo(self):
        sem = [n for n in notas_importaveis() if conteudo.capitulo_para(n, CONFIG["capitulos"]) is None]
        self.assertEqual(sem, [], f"{len(sem)} nota(s) sem capítulo: amplie os padrões de ebook/capitulos.json")

    def test_todo_capitulo_recebe_ao_menos_uma_nota(self):
        recebidos = {conteudo.capitulo_para(n, CONFIG["capitulos"]) for n in notas_importaveis()}
        vazios = [c["slug"] for c in CONFIG["capitulos"] if c["slug"] not in recebidos]
        self.assertEqual(vazios, [])

    def test_texto_integral_do_guia_do_usuario_nao_entra_no_banco(self):
        integral = [n for n in notas_importaveis() if "texto integral" in n]
        self.assertEqual(integral, [], "o texto integral do guia (compilado de sites de terceiros) deve ficar fora do ebook")
        self.assertTrue(any("Fonte - Guia Mestre" in p for p in CONFIG["excluir_arquivos"]))
        self.assertIn("Pessoal", CONFIG["excluir_arquivos"])

    def test_padroes_nao_sao_vazios_nem_curtos_demais(self):
        for c in CONFIG["capitulos"]:
            for padrao in c["padroes"]:
                self.assertGreaterEqual(len(padrao), 3, f"{c['slug']}: padrão curto demais ({padrao!r}) casaria com nota alheia")

    def test_ordem_de_precedencia_letreiro_v2_fica_no_capitulo_de_design(self):
        alvo = "cofre-obsidian/Modelos/Letreiro FAMÍLIA v2 (disco e haste).md"
        self.assertEqual(conteudo.capitulo_para(alvo, CONFIG["capitulos"]), "do-desenho-ao-design")
        self.assertEqual(conteudo.capitulo_para("cofre-obsidian/Modelos/Letreiro FAMÍLIA.md", CONFIG["capitulos"]), "letreiros-da-familia")


if __name__ == "__main__":
    unittest.main()
