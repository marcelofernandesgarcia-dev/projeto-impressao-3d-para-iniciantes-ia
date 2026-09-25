"""Guarda do CLAUDE.md do projeto: carga fixa de arranque enxuta e regras essenciais presentes (V3 a V5 do plano do cofre)."""

import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TEXTO = (RAIZ / "CLAUDE.md").read_text(encoding="utf-8")

# Orçamento: o CLAUDE.md é carregado a cada conversa. Tinha 17 302 B em 25/09/2026 e passou a 9 257 B depois de mover a
# referência técnica para o cofre. O teto abaixo impede que ele volte a engordar sem decisão consciente.
TETO_BYTES = 12_000


class TestClaudeMd(unittest.TestCase):
    def test_carga_fixa_dentro_do_orcamento(self):
        tamanho = len(TEXTO.encode("utf-8"))
        self.assertLessEqual(tamanho, TETO_BYTES,
                             f"CLAUDE.md com {tamanho} B (teto {TETO_BYTES}): mova detalhe técnico para o cofre (nota Guia técnico)")

    def test_regras_essenciais_presentes(self):
        for trecho in ("## Protocolo de sessão: cofre primeiro", "## Proibido alucinar",
                       "A memória do modelo não vale como fonte", "cofre.py estado", "cofre.py buscar", "cofre.py checkpoint",
                       "Informação não localizada no cofre nem nos arquivos do projeto", "## Regra de validação",
                       "## Referências do usuário", "Informação normativa não localizada", "Apresentar plano antes de qualquer ação"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, TEXTO)
        self.assertIn("uso e cunho pessoal", TEXTO.lower())

    def test_referencia_tecnica_foi_para_o_cofre_sem_perda(self):
        guia = RAIZ / "cofre-obsidian" / "Guia técnico do projeto (movido do CLAUDE.md).md"
        self.assertTrue(guia.exists())
        conteudo = guia.read_text(encoding="utf-8")
        for secao in ("## Fatos verificados", "## Automação do ciclo", "## Biblioteca de módulos", "## Arte em camadas de cor",
                      "## Banco de dados do ebook", "## Letreiro FAMÍLIA e parâmetros locais", "## Skill `ideia-para-peca-3d`",
                      "## Skill `openscad-parametrico`", "## Skill `uso-e-viabilidade-3d`"):
            with self.subTest(secao=secao):
                self.assertIn(secao, conteudo)
                self.assertNotIn(secao, TEXTO)

    def test_referencias_do_claude_md_apontam_para_scripts_que_existem(self):
        for script in ("cofre.py", "sincronizar_cofre.py", "ciclo.py"):
            with self.subTest(script=script):
                self.assertTrue((RAIZ / "scripts" / script).exists())
                self.assertIn(script, TEXTO)


if __name__ == "__main__":
    unittest.main()
