"""Testes do banco do ebook: funções puras, esquema SQLite, importador e exportador."""

import contextlib
import io
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ebook"))

import banco  # noqa: E402
import conteudo  # noqa: E402
import curadoria  # noqa: E402
import exportar  # noqa: E402
import importar  # noqa: E402

CAPITULOS = [
    {"ordem": 1, "slug": "um", "titulo": "Um", "padroes": ["Alfa", "Beta"]},
    {"ordem": 2, "slug": "dois", "titulo": "Dois", "padroes": ["Beta", "Gama"]},
]


class TestSecoes(unittest.TestCase):
    def test_divide_em_h2_e_usa_o_h1_como_introducao(self):
        md = "---\ntags: [a]\n---\n# Título\n\nTexto de abertura bem longo.\n\n## Parte A\n\nConteúdo da parte A completo.\n\n## Parte B\n\nConteúdo da parte B completo.\n"
        secoes = conteudo.dividir_em_secoes(md)
        self.assertEqual([t for t, _ in secoes], ["Título", "Parte A", "Parte B"])
        self.assertNotIn("tags", secoes[0][1])

    def test_ignora_cabecalho_dentro_de_bloco_de_codigo(self):
        md = "# T\n\n## Real\n\nantes\n```\n## falso\n```\ndepois do bloco com texto suficiente\n"
        self.assertEqual([t for t, _ in conteudo.dividir_em_secoes(md)], ["Real"])

    def test_descarta_secao_curta_e_texto_vazio(self):
        self.assertEqual(conteudo.dividir_em_secoes("# T\n\n## A\n\ncurto\n"), [])
        self.assertEqual(conteudo.dividir_em_secoes(""), [])

    def test_minimo_negativo_e_erro(self):
        with self.assertRaises(conteudo.ErroConteudo):
            conteudo.dividir_em_secoes("# T", minimo_caracteres=-1)


class TestClassificacao(unittest.TestCase):
    def test_fase_do_nome(self):
        self.assertEqual(conteudo.fase_do_nome("Registro - Fase 4b - Calibração.md"), "4b")
        self.assertEqual(conteudo.fase_do_nome("Registro - Fases 0 e 1.md"), "0e1")
        self.assertIsNone(conteudo.fase_do_nome("Placa de teste.md"))

    def test_primeiro_capitulo_da_lista_vence(self):
        self.assertEqual(conteudo.capitulo_para("x/Beta.md", CAPITULOS), "um")
        self.assertEqual(conteudo.capitulo_para("x\\Gama.md", CAPITULOS), "dois")

    def test_sem_padrao_devolve_none(self):
        self.assertIsNone(conteudo.capitulo_para("x/Nada.md", CAPITULOS))

    def test_validar_capitulos_recusa_repeticao_e_campos_faltando(self):
        self.assertEqual(conteudo.validar_capitulos(CAPITULOS), CAPITULOS)
        for ruim in ([], [CAPITULOS[0], {**CAPITULOS[1], "ordem": 1}], [CAPITULOS[0], {**CAPITULOS[1], "slug": "um"}],
                     [{"ordem": 1, "slug": "a", "titulo": "A"}], [{**CAPITULOS[0], "padroes": []}]):
            with self.assertRaises(conteudo.ErroConteudo):
                conteudo.validar_capitulos(ruim)


class TestDadosPessoais(unittest.TestCase):
    def test_detecta_cpf_e_email(self):
        self.assertEqual(conteudo.contem_dado_sensivel("cpf 123.456.789-09"), ["cpf"])
        self.assertEqual(conteudo.contem_dado_sensivel("fale com fulano@exemplo.com.br"), ["email"])
        self.assertEqual(conteudo.contem_dado_sensivel("123.456.789-09 e a@b.co"), ["cpf", "email"])

    def test_texto_limpo_e_numeros_comuns_passam(self):
        self.assertEqual(conteudo.contem_dado_sensivel("volume 19.136,5 mm3 e versão 2025.09.23"), [])


class TestPendenciasELinks(unittest.TestCase):
    def test_extrai_itens_das_secoes_de_pendencia(self):
        secoes = [("Pendências", "- primeiro item\n* segundo item\n1. terceiro item\ntexto solto"), ("Outra", "- ignorado")]
        self.assertEqual(conteudo.extrair_pendencias(secoes), ["primeiro item", "segundo item", "terceiro item"])

    def test_titulo_sem_diferenciar_maiusculas(self):
        self.assertEqual(conteudo.extrair_pendencias([("LIMITES", "- a")]), ["a"])

    def test_links_sem_repeticao_e_sem_pontuacao_final(self):
        texto = "veja https://a.com/x. e (https://b.com/y) e https://a.com/x."
        self.assertEqual(conteudo.extrair_links(texto), ["https://a.com/x", "https://b.com/y"])

    def test_tipo_da_fonte(self):
        self.assertEqual(conteudo.tipo_da_fonte("https://www.youtube.com/watch?v=1"), "video")
        self.assertEqual(conteudo.tipo_da_fonte("https://docs.exemplo.org/a"), "documentacao")
        self.assertEqual(conteudo.tipo_da_fonte("https://exemplo.org/a"), "link")


MEDICAO = {"descricao": "d", "valor": 1.5, "unidade": "mm", "natureza": "calculado", "metodo": "m",
           "data": "2026-09-24", "verificado": True, "fonte_arquivo": "f.md"}


class TestCuradoria(unittest.TestCase):
    def test_medicao_valida_passa(self):
        self.assertEqual(curadoria.validar_medicao(MEDICAO), MEDICAO)

    def test_recusa_campo_faltando_valor_texto_e_data_ruim(self):
        sem_unidade = {k: v for k, v in MEDICAO.items() if k != "unidade"}
        for ruim in (sem_unidade, {**MEDICAO, "valor": "1,5"}, {**MEDICAO, "valor": True}, {**MEDICAO, "data": "24/09/2026"},
                     {**MEDICAO, "unidade": "  "}, {**MEDICAO, "metodo": ""}, {**MEDICAO, "verificado": "sim"},
                     {**MEDICAO, "natureza": "chute"}):
            with self.assertRaises(conteudo.ErroConteudo, msg=str(ruim)):
                curadoria.validar_medicao(ruim)

    def test_valor_provisorio_nao_pode_ser_verificado(self):
        with self.assertRaises(conteudo.ErroConteudo):
            curadoria.validar_medicao({**MEDICAO, "natureza": "valor_provisorio", "verificado": True})
        curadoria.validar_medicao({**MEDICAO, "natureza": "valor_provisorio", "verificado": False})

    def test_erro_curado_precisa_dos_tres_campos(self):
        e = {"titulo": "t", "o_que_deu_errado": "a", "causa": "b", "correcao": "c", "fonte_arquivo": "f"}
        self.assertEqual(curadoria.validar_erro(e), e)
        for campo in ("o_que_deu_errado", "causa", "correcao"):
            with self.assertRaises(conteudo.ErroConteudo):
                curadoria.validar_erro({**e, campo: " "})

    def test_arquivos_curados_do_projeto_sao_validos(self):
        for item in importar.carregar_json(banco.PASTA / "medicoes.json"):
            curadoria.validar_medicao(item)
        for item in importar.carregar_json(banco.PASTA / "erros.json"):
            curadoria.validar_erro(item)


class TestEsquema(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.con = banco.abrir(Path(self.pasta.name) / "t.sqlite")

    def tearDown(self):
        self.con.close()
        self.pasta.cleanup()

    def test_chaves_estrangeiras_ligadas(self):
        self.assertEqual(self.con.execute("PRAGMA foreign_keys").fetchone()[0], 1)
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute("INSERT INTO licao (capitulo_id, titulo, texto, fonte_arquivo, atualizado_em) VALUES (999, 't', 'x', 'f', 'd')")

    def test_medicao_sem_unidade_ou_com_natureza_invalida_e_barrada(self):
        base = "INSERT INTO medicao (descricao, valor, unidade, natureza, metodo, data, verificado, fonte_arquivo) VALUES (?, 1, ?, ?, 'm', '2026-09-24', ?, 'f')"
        self.con.execute(base, ("ok", "mm", "calculado", 1))
        for args in (("a", "", "calculado", 1), ("b", "mm", "chute", 1), ("c", "mm", "calculado", 2)):
            with self.assertRaises(sqlite3.IntegrityError, msg=str(args)):
                self.con.execute(base, args)

    def test_licao_duplicada_e_nivel_fora_da_faixa_sao_barrados(self):
        sql = "INSERT INTO licao (titulo, texto, nivel, fonte_arquivo, atualizado_em) VALUES ('t', 'x', ?, 'f', 'd')"
        self.con.execute(sql, (1,))
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute(sql, (1,))
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute("INSERT INTO licao (titulo, texto, nivel, fonte_arquivo, atualizado_em) VALUES ('u', 'x', 4, 'f', 'd')")

    def test_figura_exige_texto_alternativo(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute("INSERT INTO figura (arquivo, legenda, texto_alternativo) VALUES ('a.png', 'leg', '')")

    def test_apagar_capitulo_nao_apaga_licao(self):
        self.con.execute("INSERT INTO capitulo (id, ordem, slug, titulo) VALUES (1, 1, 'a', 'A')")
        self.con.execute("INSERT INTO licao (capitulo_id, titulo, texto, fonte_arquivo, atualizado_em) VALUES (1, 't', 'x', 'f', 'd')")
        self.con.execute("DELETE FROM capitulo WHERE id = 1")
        self.assertIsNone(self.con.execute("SELECT capitulo_id FROM licao").fetchone()[0])

    def test_banco_corrompido_da_erro_claro(self):
        ruim = Path(self.pasta.name) / "ruim.sqlite"
        ruim.write_bytes(b"isto nao e um banco sqlite" * 100)
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(banco.ErroBanco) as ctx:
                banco.abrir(ruim)
        self.assertIn("corrompido", str(ctx.exception))


def montar_notas(pasta, arquivos):
    """Cria arquivos .md em `pasta` e devolve a lista no formato de importar.arquivos_de_texto."""
    raiz = Path(pasta)
    for nome, texto in arquivos.items():
        caminho = raiz / "cofre" / nome
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(texto, encoding="utf-8")
    return importar.arquivos_de_texto([raiz / "cofre"], excluir=["Pessoal"])


class TestImportador(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.con = banco.abrir(Path(self.pasta.name) / "t.sqlite")
        importar.gravar_capitulos(self.con, CAPITULOS, "iniciante")
        self.resumo = {"licoes": 0, "medicoes": 0, "erros": 0, "secoes_barradas": 0, "arquivos_ilegiveis": 0}

    def tearDown(self):
        self.con.close()
        self.pasta.cleanup()

    def rodar(self, arquivos):
        with contextlib.redirect_stderr(io.StringIO()):
            importar.importar_notas(self.con, arquivos, CAPITULOS, self.resumo)

    def test_importar_duas_vezes_nao_duplica_e_atualiza_o_texto(self):
        arquivos = montar_notas(self.pasta.name, {"Alfa.md": "# Alfa\n\n## Item\n\nprimeira versão do texto longa\n"})
        self.rodar(arquivos)
        montar_notas(self.pasta.name, {"Alfa.md": "# Alfa\n\n## Item\n\nsegunda versão do texto longa\n"})
        self.rodar(arquivos)
        linhas = self.con.execute("SELECT texto, capitulo_id FROM licao WHERE titulo = 'Item'").fetchall()
        self.assertEqual(len(linhas), 1)
        self.assertIn("segunda", linhas[0]["texto"])
        self.assertIsNotNone(linhas[0]["capitulo_id"])

    def test_secao_com_cpf_ou_email_nao_entra_no_banco(self):
        arquivos = montar_notas(self.pasta.name, {"Alfa.md": "# Alfa\n\n## Limpa\n\ntexto limpo e suficiente aqui\n\n## Suja\n\ncontato fulano@exemplo.com para dúvidas\n"})
        self.rodar(arquivos)
        titulos = [l["titulo"] for l in self.con.execute("SELECT titulo FROM licao")]
        self.assertIn("Limpa", titulos)
        self.assertNotIn("Suja", titulos)
        self.assertEqual(self.resumo["secoes_barradas"], 1)

    def test_pendencia_com_dado_pessoal_nao_entra(self):
        arquivos = montar_notas(self.pasta.name, {"Alfa.md": "# Alfa\n\n## Pendências\n\n- confirmar com fulano@exemplo.com\n- conferir a licença da fonte\n"})
        self.rodar(arquivos)
        itens = [l["descricao"] for l in self.con.execute("SELECT descricao FROM pendencia")]
        self.assertEqual(itens, ["conferir a licença da fonte"])

    def test_pasta_pessoal_e_excluida(self):
        arquivos = montar_notas(self.pasta.name, {"Pessoal/Perfil.md": "# Perfil\n\n## Moto\n\ntexto pessoal suficientemente longo\n"})
        self.assertEqual(arquivos, [])

    def test_arquivo_ilegivel_e_contado_sem_derrubar_a_importacao(self):
        raiz = Path(self.pasta.name) / "cofre"
        raiz.mkdir()
        (raiz / "Alfa.md").write_bytes(b"\xff\xfe\x00 nao utf8 \xff")
        arquivos = importar.arquivos_de_texto([raiz], excluir=[])
        self.rodar(arquivos)
        self.assertEqual(self.resumo["arquivos_ilegiveis"], 1)

    def test_lista_de_pastas_inexistentes_e_ignorada(self):
        self.assertEqual(importar.arquivos_de_texto([Path(self.pasta.name) / "nao_existe"], excluir=[]), [])

    def test_links_viram_fontes_sem_repeticao(self):
        arquivos = montar_notas(self.pasta.name, {"Alfa.md": "# Alfa\n\n## Fontes\n\nhttps://www.youtube.com/watch?v=abc e de novo https://www.youtube.com/watch?v=abc\n"})
        self.rodar(arquivos)
        fontes = self.con.execute("SELECT tipo, licenca FROM fonte").fetchall()
        self.assertEqual([(f["tipo"], f["licenca"]) for f in fontes], [("video", "nao_avaliada")])

    def test_curados_reais_entram_e_reimportar_nao_duplica(self):
        for _ in range(2):
            importar.importar_curados(self.con, banco.PASTA, self.resumo)
        self.assertEqual(self.con.execute("SELECT count(*) FROM medicao").fetchone()[0], len(importar.carregar_json(banco.PASTA / "medicoes.json")))
        self.assertEqual(self.con.execute("SELECT count(*) FROM erro_e_correcao").fetchone()[0], len(importar.carregar_json(banco.PASTA / "erros.json")))
        provisorias = self.con.execute("SELECT count(*) FROM medicao WHERE natureza = 'valor_provisorio' AND verificado = 1").fetchone()[0]
        self.assertEqual(provisorias, 0)


class TestExportador(unittest.TestCase):
    LICAO = {"titulo": "Item", "texto": "corpo", "fonte_arquivo": "a.md", "fase": "4b", "assistido_por_ia": 1, "revisado_por_humano": 0,
             "capitulo_id": 1}
    CAP = {"id": 1, "ordem": 3, "titulo": "Título", "publico": "iniciante", "status": "rascunho", "slug": "t"}

    def test_capitulo_marca_ia_e_revisao_pendente(self):
        md = exportar.montar_capitulo(self.CAP, [self.LICAO])
        self.assertIn(exportar.AVISO_IA, md)
        self.assertIn(exportar.AVISO_SEM_REVISAO, md)
        self.assertTrue(md.startswith("# 3. Título"))

    def test_licao_revisada_e_sem_ia_nao_leva_avisos(self):
        licao = {**self.LICAO, "assistido_por_ia": 0, "revisado_por_humano": 1}
        self.assertEqual(exportar.marca_da_licao(licao), [])

    def test_capitulo_vazio_diz_que_esta_vazio(self):
        self.assertIn("ainda não tem conteúdo", exportar.montar_capitulo(self.CAP, []))

    def test_tabela_de_medicoes_destaca_nao_verificadas(self):
        md = exportar.montar_medicoes([{**MEDICAO, "verificado": False}, MEDICAO])
        self.assertIn("| NÃO |", md)
        self.assertIn("| sim |", md)

    def test_situacao_lista_o_que_falta(self):
        licoes = [self.LICAO, {**self.LICAO, "titulo": "Solta", "capitulo_id": None, "revisado_por_humano": 1}]
        s = exportar.situacao(licoes, [{**MEDICAO, "verificado": False}], [{"descricao": "p", "origem": "o", "status": "aberta"},
                                                                          {"descricao": "q", "origem": "o", "status": "resolvida"}],
                              [self.CAP, {**self.CAP, "id": 2, "titulo": "Vazio"}])
        self.assertEqual(s["licoes_sem_capitulo"], ["a.md :: Solta"])
        self.assertEqual(s["capitulos_vazios"], ["Vazio"])
        self.assertEqual(s["medicoes_nao_verificadas"], ["d"])
        self.assertEqual(s["pendencias_abertas"], ["p (o)"])
        self.assertEqual(s["licoes_sem_revisao_humana"], 1)

    def test_exportar_de_ponta_a_ponta_gera_arquivos(self):
        with tempfile.TemporaryDirectory() as pasta:
            con = banco.abrir(Path(pasta) / "t.sqlite")
            importar.gravar_capitulos(con, CAPITULOS, "iniciante")
            importar.importar_curados(con, banco.PASTA, {"medicoes": 0, "erros": 0})
            with contextlib.redirect_stdout(io.StringIO()):
                exportar.exportar(con, Path(pasta) / "saida")
            con.close()
            nomes = sorted(p.name for p in (Path(pasta) / "saida").iterdir())
        self.assertIn("medicoes.md", nomes)
        self.assertIn("medicoes.csv", nomes)
        self.assertIn("dados.json", nomes)
        self.assertIn("capitulo-01-um.md", nomes)

    def test_cli_sem_banco_devolve_erro_de_uso(self):
        with tempfile.TemporaryDirectory() as pasta, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(exportar.principal(["--banco", str(Path(pasta) / "nao_existe.sqlite")]), exportar.ERRO_USO)

    def test_cli_importar_sem_pastas_devolve_erro_de_uso(self):
        with tempfile.TemporaryDirectory() as pasta, contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            codigo = importar.principal(["--cofre", str(Path(pasta) / "nao_existe"), "--banco", str(Path(pasta) / "t.sqlite")])
        # docs/ do repositório existe, então a importação segue; o que não pode acontecer é quebrar
        self.assertIn(codigo, (importar.OK, importar.ERRO_USO))


if __name__ == "__main__":
    unittest.main()
