"""Testes do gerenciador do cofre (busca, metadados, verificação, fatos verificáveis, estado, decisões e pendências)."""

import json
import os
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import cofre as c  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
NOTA = "---\ntipo: modelo\nstatus: ativo\ndata: 2026-09-24\nresumo: Placa de teste com furos.\n---\n# Placa de teste\n\nTexto sobre a placa e o parafuso M4.\n"


def nota(pasta, relativo, texto=NOTA):
    alvo = Path(pasta) / relativo
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_text(texto, encoding="utf-8", newline="\n")
    return alvo


class TestFrontmatter(unittest.TestCase):
    def test_le_campos_simples_e_listas(self):
        fm = c.ler_frontmatter("---\ntipo: modelo\nfatos:\n  - a = 1 <- x.json#a\n  - b = 2 <- y.json#b\nresumo: um: dois\n---\ncorpo")
        self.assertEqual(fm["tipo"], "modelo")
        self.assertEqual(fm["fatos"], ["a = 1 <- x.json#a", "b = 2 <- y.json#b"])
        self.assertEqual(fm["resumo"], "um: dois")

    def test_sem_frontmatter(self):
        self.assertEqual(c.ler_frontmatter("# só título"), {})
        self.assertEqual(c.dividir_frontmatter("# só título"), ([], "# só título"))
        self.assertEqual(c.dividir_frontmatter("---\nsem fechar"), ([], "---\nsem fechar"))

    def test_definir_campo_novo_substitui_e_cria(self):
        t = c.definir_campo("---\ntags: [a]\n---\n# T\n", "resumo", "x")
        self.assertIn("resumo: x", t)
        self.assertIn("tags: [a]", t)
        self.assertTrue(t.endswith("# T\n"))
        t2 = c.definir_campo(t, "resumo", "y")
        self.assertEqual(t2.count("resumo:"), 1)
        self.assertIn("resumo: y", t2)
        criado = c.definir_campo("# T\n", "tipo", "guia")
        self.assertTrue(criado.startswith("---\ntipo: guia\n---\n"))

    def test_definir_campo_nao_quebra_quando_valor_tem_quebra_de_linha(self):
        t = c.definir_campo("---\na: 1\n---\n# T\n", "resumo", "linha1\nlinha2")
        self.assertEqual(c.ler_frontmatter(t)["resumo"], "linha1 linha2")


class TestResumoETipo(unittest.TestCase):
    def test_sugere_a_primeira_frase_de_conteudo(self):
        corpo = "# T\nÍndice: [[X]] · Plano: [[Y]]\n\nPrimeira frase **importante** com [[Link|alias]] e `código`.\n\nOutra."
        self.assertEqual(c.sugerir_resumo(corpo), "Primeira frase importante com alias e código.")

    def test_pula_tabela_codigo_embed_e_titulos(self):
        corpo = "# T\n| a | b |\n```\ncódigo longo o bastante\n```\n![[img.png]]\n## Sub\n- Primeiro item da lista com texto\n"
        self.assertEqual(c.sugerir_resumo(corpo), "Primeiro item da lista com texto")

    def test_trunca_em_palavra_e_devolve_vazio_sem_conteudo(self):
        longo = "palavra " * 60
        r = c.sugerir_resumo("# T\n" + longo, limite=50)
        self.assertLessEqual(len(r), 53)
        self.assertTrue(r.endswith("..."))
        self.assertEqual(c.sugerir_resumo("# T\n\n| a |\n"), "")

    def test_tipo_inferido(self):
        casos = {"Modelos/A.md": "modelo", "Biblioteca/A.md": "biblioteca", "Estudos/A.md": "estudo",
                 "Referências/A.md": "referencia", "Referências/00 Índice.md": "indice", "Registro - X.md": "registro",
                 "Regra - X.md": "regra", "Skill x.md": "skill", "Plano - X.md": "plano", "Impressão 3D - MOC.md": "indice",
                 "Qualquer coisa.md": "guia", "00 Estado atual.md": "estado", "02 Decisões.md": "decisoes"}
        for rel, tipo in casos.items():
            with self.subTest(rel=rel):
                self.assertEqual(c.tipo_inferido(rel), tipo)


class TestBusca(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cofre = Path(self.tmp.name) / "Cerebro Pessoal" / "Impressão 3D"
        nota(self.cofre, "A.md", NOTA)
        nota(self.cofre, "Sub/B.md", NOTA.replace("Placa de teste", "Suporte de celular").replace("furos", "garras")
             .replace("Texto sobre a placa e o parafuso M4.", "O celular fica preso por garras e trava.\nSegunda linha sem o termo."))

    def tearDown(self):
        self.tmp.cleanup()

    def test_acha_sem_diferenciar_acento_nem_maiuscula(self):
        achados = c.buscar(self.cofre, ["CELULAR"])
        self.assertEqual([a["caminho"] for a in achados], ["Sub/B.md"])
        self.assertTrue(any("celular" in t.lower() for _, t in achados[0]["trechos"]))
        self.assertEqual([a["caminho"] for a in c.buscar(self.cofre, ["informacao"])], [])
        self.assertTrue(c.buscar(self.cofre, ["parafuso"]))

    def test_todos_os_termos_e_devolve_numero_de_linha(self):
        achados = c.buscar(self.cofre, ["celular", "garras"])
        self.assertEqual(len(achados), 1)
        linhas = [i for i, _ in achados[0]["trechos"]]
        self.assertTrue(all(isinstance(i, int) and i > 0 for i in linhas))
        self.assertEqual(c.buscar(self.cofre, ["celular", "inexistente"]), [])

    def test_nao_devolve_a_nota_inteira(self):
        achados = c.buscar(self.cofre, ["garras"], linhas_por_nota=1, largura=20)
        for a in achados:
            self.assertLessEqual(len(a["trechos"]), 1)
            self.assertLessEqual(len(a["trechos"][0][1]), 23)

    def test_termos_vazios_e_limite(self):
        with self.assertRaises(c.ErroCofre):
            c.buscar(self.cofre, ["", "  "])
        self.assertEqual(len(c.buscar(self.cofre, ["a"], maximo=1)), 1)

    def test_cofre_inexistente(self):
        with self.assertRaises(c.ErroCofre):
            c.buscar(Path(self.tmp.name) / "nao_existe", ["x"])


class TestVerificar(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        self.cofre = self.raiz / "Cerebro Pessoal" / "Impressão 3D"
        self.outra = self.raiz / "Cerebro Pessoal" / "Outra pasta"

    def tearDown(self):
        self.tmp.cleanup()

    def erros(self, **kw):
        return [(n, cam, m) for n, cam, m in c.verificar(self.cofre, **kw) if n == "erro"]

    def test_cofre_correto_nao_tem_erro(self):
        nota(self.cofre, "A.md", NOTA + "Veja [[B]].\n")
        nota(self.cofre, "B.md", NOTA.replace("Placa de teste", "B") + "Volta a [[A]].\n")
        self.assertEqual(self.erros(), [])

    def test_metadado_ausente_tipo_invalido_e_resumo_longo(self):
        nota(self.cofre, "A.md", "---\ntipo: coisa\nstatus: ativo\ndata: 2026-01-01\n---\n# A\n")
        nota(self.cofre, "B.md", "# B sem frontmatter\n[[A]]\n")
        nota(self.cofre, "C.md", NOTA.replace("Placa de teste com furos.", "x" * 400) + "[[A]]\n")
        msgs = " | ".join(m for _, _, m in self.erros())
        self.assertIn("metadado obrigatório ausente: resumo", msgs)
        self.assertIn("tipo inválido 'coisa'", msgs)
        self.assertIn("resumo com 400", msgs)
        self.assertIn("metadado obrigatório ausente: tipo", msgs)

    def test_link_quebrado_e_link_para_outra_pasta_do_mesmo_cofre(self):
        nota(self.outra, "Externa.md", "# Externa\n")
        nota(self.cofre, "A.md", NOTA + "[[Externa]] e [[Não existe]] e [[Externa#secao|alias]]\n")
        msgs = [m for _, _, m in self.erros()]
        self.assertEqual(msgs, ["link quebrado: [[Não existe]]"])

    def test_link_com_caminho_embed_de_imagem_e_ignora_codigo(self):
        (self.cofre / "Referências").mkdir(parents=True)
        (self.cofre / "Referências" / "foto.png").write_bytes(b"png")
        nota(self.cofre, "A.md", NOTA + "![[foto.png]]\n![[Referências/foto.png]]\n`[[código]]`\n```\n[[bloco]]\n```\n![[some.png]]\n")
        msgs = [m for _, _, m in self.erros()]
        self.assertEqual(msgs, ["link quebrado: [[some.png]]"])

    def test_nota_orfa_e_aviso_e_notas_fixas_nao(self):
        nota(self.cofre, "A.md", NOTA)
        nota(self.cofre, "00 Estado atual.md", NOTA)
        avisos = [(cam, m) for n, cam, m in c.verificar(self.cofre) if n == "aviso"]
        self.assertIn(("A.md", "nota órfã: nenhuma outra nota aponta para ela"), avisos)
        self.assertFalse(any(cam == "00 Estado atual.md" for cam, _ in avisos))

    def test_nome_repetido_em_outra_pasta_e_link_ambiguo(self):
        nota(self.outra, "README.md", "# R\n")
        nota(self.cofre, "README.md", NOTA)
        nota(self.cofre, "A.md", NOTA + "[[README]]\n")
        msgs = [m for n, _, m in c.verificar(self.cofre) if n == "aviso"]
        self.assertTrue(any("repetido" in m for m in msgs))
        self.assertTrue(any("ambíguo" in m for m in msgs))

    def test_fatos_conferem_divergem_e_falham_com_seguranca(self):
        (self.raiz / "params").mkdir()
        (self.raiz / "params" / "m.json").write_text(json.dumps({"celular": {"largura": 82.8, "lista": [1, 2]}, "ok": True, "nome": "x"}),
                                                      encoding="utf-8")
        boas = ["largura = 82.8 <- params/m.json#celular.largura", "largura com vírgula = 82,8 <- params/m.json#celular.largura",
                "segundo = 2 <- params/m.json#celular.lista.1", "ativo = true <- params/m.json#ok", "nome = x <- params/m.json#nome"]
        self.assertEqual(c.verificar_fatos(boas, self.raiz), [])
        ruins = ["largura = 80 <- params/m.json#celular.largura", "sem formato", "x = 1 <- params/nao.json#a", "x = 1 <- params/m.json#celular.nada",
                 "x = 1 <- ../fora.json#a", "ativo = false <- params/m.json#ok", "nome = y <- params/m.json#nome"]
        msgs = c.verificar_fatos(ruins, self.raiz)
        self.assertEqual(len(msgs), len(ruins))
        self.assertIn("diverge: nota diz 80, arquivo diz 82.8", msgs[0])
        self.assertIn("mal formado", msgs[1])
        self.assertIn("não existe", msgs[2])
        self.assertIn("fora do repositório", msgs[4])

    def test_fato_com_json_ilegivel(self):
        (self.raiz / "quebrado.json").write_text("{nao", encoding="utf-8")
        self.assertIn("ilegível", c.verificar_fatos(["x = 1 <- quebrado.json#a"], self.raiz)[0])

    def test_verificar_liga_fatos_a_nota(self):
        (self.raiz / "p.json").write_text(json.dumps({"v": 3}), encoding="utf-8")
        nota(self.cofre, "A.md", NOTA.replace("resumo:", "fatos:\n  - v = 4 <- p.json#v\nresumo:"))
        msgs = [m for _, _, m in self.erros(raiz_repo=self.raiz)]
        self.assertTrue(any("diverge" in m for m in msgs))


class TestMetadadosEIndice(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cofre = Path(self.tmp.name) / "Cerebro Pessoal" / "Impressão 3D"

    def tearDown(self):
        self.tmp.cleanup()

    def test_propoe_so_o_que_falta_e_nao_sobrescreve(self):
        nota(self.cofre, "Modelos/M.md", "---\ntags: [x]\ncriado: 2026-09-20\nstatus: testado\n---\n# M\nDescrição do modelo M com bastante texto.\n")
        p = c.propor_metadados(self.cofre)
        self.assertEqual(set(p["Modelos/M.md"]), {"tipo", "data", "resumo"})
        self.assertEqual(p["Modelos/M.md"]["data"], "2026-09-20")
        self.assertEqual(p["Modelos/M.md"]["tipo"], "modelo")
        c.aplicar_metadados(self.cofre, p)
        fm = c.ler_frontmatter((self.cofre / "Modelos/M.md").read_text(encoding="utf-8"))
        self.assertEqual((fm["status"], fm["tags"], fm["tipo"]), ("testado", "[x]", "modelo"))
        self.assertEqual(c.propor_metadados(self.cofre), {})          # idempotente

    def test_resumo_cai_no_titulo_quando_a_nota_nao_tem_texto(self):
        nota(self.cofre, "V.md", "# Título da nota\n")
        self.assertEqual(c.propor_metadados(self.cofre)["V.md"]["resumo"], "Título da nota")

    def test_indice_lista_notas_ordenadas_e_nao_lista_a_si_mesmo(self):
        nota(self.cofre, "B.md", NOTA)
        nota(self.cofre, "A.md", NOTA.replace("modelo", "estudo").replace("|", "/"))
        n = c.gravar_indice(self.cofre)
        texto = (self.cofre / c.NOME_INDICE).read_text(encoding="utf-8")
        self.assertEqual(n, 2)
        self.assertLess(texto.index("[[A]]"), texto.index("[[B]]"))      # estudo antes de modelo
        self.assertNotIn("[[01 Índice]]", texto)
        self.assertEqual(c.gravar_indice(self.cofre), 2)                  # regenerar não duplica a si mesmo

    def test_indice_usa_caminho_quando_o_nome_se_repete_no_cofre(self):
        nota(self.cofre.parent / "Outra", "README.md", "# R\n")
        nota(self.cofre, "README.md", NOTA)
        c.gravar_indice(self.cofre)
        texto = (self.cofre / c.NOME_INDICE).read_text(encoding="utf-8")
        self.assertIn("[[Impressão 3D/README|README]]", texto)


class TestEstadoDecisoesPendencias(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cofre = Path(self.tmp.name) / "Impressão 3D"
        nota(self.cofre, c.NOME_ESTADO, "---\ntipo: estado\n---\n# E\n\n## Últimas atividades\n\n## Próximo passo\n1. algo\n")
        nota(self.cofre, c.NOME_DECISOES, "---\ntipo: decisoes\n---\n| Data | D |\n|---|---|\n")
        nota(self.cofre, c.NOME_PENDENCIAS, "---\ntipo: pendencias\n---\n## Abertas\n- [ ] antiga (desde 2026-01-01)\n")
        self.agora = datetime(2026, 9, 25, 10, 30)

    def tearDown(self):
        self.tmp.cleanup()

    def test_checkpoint_guarda_as_dez_ultimas_e_mantem_o_resto(self):
        for i in range(13):
            c.registrar_checkpoint(self.cofre, f"atividade {i}", agora=self.agora)
        texto = (self.cofre / c.NOME_ESTADO).read_text(encoding="utf-8")
        itens = [l for l in texto.split("\n") if l.startswith("- 2026-09-25 10:30:")]
        self.assertEqual(len(itens), c.MAXIMO_ATIVIDADES)
        self.assertIn("atividade 12", itens[0])
        self.assertNotIn("atividade 2:", texto)
        self.assertIn("## Próximo passo", texto)
        self.assertIn("1. algo", texto)

    def test_checkpoint_cria_secao_e_valida(self):
        (self.cofre / c.NOME_ESTADO).write_text("# E\n", encoding="utf-8")
        c.registrar_checkpoint(self.cofre, "feito", agora=self.agora)
        self.assertIn("## Últimas atividades", (self.cofre / c.NOME_ESTADO).read_text(encoding="utf-8"))
        with self.assertRaises(c.ErroCofre):
            c.registrar_checkpoint(self.cofre, "  ")
        (self.cofre / c.NOME_ESTADO).unlink()
        with self.assertRaises(c.ErroCofre):
            c.registrar_checkpoint(self.cofre, "x")

    def test_decisao_acrescenta_linha_e_escapa_barra(self):
        linha = c.registrar_decisao(self.cofre, "usar A | B", "porque sim", "usuario", "nota X", agora=self.agora)
        self.assertEqual(linha, "| 2026-09-25 | usar A / B | porque sim | usuario | nota X |")
        self.assertTrue((self.cofre / c.NOME_DECISOES).read_text(encoding="utf-8").rstrip().endswith(linha))
        with self.assertRaises(c.ErroCofre):
            c.registrar_decisao(self.cofre, "", "m")
        with self.assertRaises(c.ErroCofre):
            c.registrar_decisao(self.cofre, "d", " ")

    def test_pendencia_registra_e_resolve_uma_so(self):
        c.registrar_pendencia(self.cofre, "medir guidão", quem="usuário", bloqueia="M3", agora=self.agora)
        c.registrar_pendencia(self.cofre, "medir celular", agora=self.agora)
        texto = (self.cofre / c.NOME_PENDENCIAS).read_text(encoding="utf-8")
        self.assertIn("- [ ] medir guidão (quem responde: usuário; bloqueia: M3; desde 2026-09-25)", texto)
        with self.assertRaises(c.ErroCofre):
            c.resolver_pendencia(self.cofre, "medir")                # 2 candidatas
        with self.assertRaises(c.ErroCofre):
            c.resolver_pendencia(self.cofre, "nada disso")           # nenhuma
        with self.assertRaises(c.ErroCofre):
            c.resolver_pendencia(self.cofre, " ")
        resolvida = c.resolver_pendencia(self.cofre, "GUIDÃO", agora=self.agora)
        self.assertTrue(resolvida.startswith("- [x] medir guidão"))
        self.assertIn("resolvida em 2026-09-25", resolvida)
        self.assertIn("- [ ] medir celular", (self.cofre / c.NOME_PENDENCIAS).read_text(encoding="utf-8"))

    def test_linha_de_comando(self):
        self.assertEqual(c.principal(["--cofre", str(self.cofre), "checkpoint", "feito pelo CLI"]), 0)
        self.assertEqual(c.principal(["--cofre", str(self.cofre), "buscar", "inexistente_zzz"]), 1)
        self.assertEqual(c.principal(["--cofre", str(self.cofre / "nao"), "estado"]), 2)
        self.assertEqual(c.principal(["--cofre", str(self.cofre), "pendencia", "--resolver", "sem correspondencia"]), 2)


class TestCofreReal(unittest.TestCase):
    """O cofre real do projeto (se existir nesta máquina) precisa estar sem erros de metadados, links e fatos."""

    def test_cofre_real_sem_erros(self):
        if not c.COFRE_PADRAO.is_dir():
            self.skipTest("cofre local não existe nesta máquina")
        erros = [f"{cam}: {m}" for n, cam, m in c.verificar(c.COFRE_PADRAO, RAIZ) if n == "erro"]
        self.assertEqual(erros, [])

    def test_espelho_versionado_tem_metadados_obrigatorios(self):
        espelho = RAIZ / "cofre-obsidian"
        for arquivo in c.listar_notas(espelho):
            fm = c.ler_frontmatter(arquivo.read_text(encoding="utf-8"))
            for campo in c.CAMPOS_OBRIGATORIOS:
                with self.subTest(nota=arquivo.name, campo=campo):
                    self.assertTrue(fm.get(campo), f"{arquivo.name} sem {campo}")


if __name__ == "__main__":
    unittest.main()
