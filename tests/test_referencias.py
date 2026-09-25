"""Testes do arquivamento de referências e da captura de imagens do registro da sessão."""

import base64
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import referencias as r  # noqa: E402

# PNG mínimo válido de 1 x 1 pixel (bytes fixos, sem dependência de biblioteca de imagem)
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")
PNG2 = PNG + b"\x00"                       # conteúdo diferente, mesmo cabeçalho
SESSAO = "cc5d1df4-9a8d-4de0-855e-291a3e487ef5"


def b64(b):
    return base64.b64encode(b).decode("ascii")


def registro(*linhas):
    return "\n".join(json.dumps(l, ensure_ascii=False) for l in linhas) + "\n"


def mensagem(imgs, texto="", papel="user", sessao=SESSAO):
    conteudo = [{"type": "text", "text": texto}] if texto else []
    conteudo += [{"type": "image", "source": {"type": "base64", "media_type": m, "data": b64(d)}} for d, m in imgs]
    return {"sessionId": sessao, "type": papel, "message": {"role": papel, "content": conteudo}}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        self.ref = self.raiz / "Referências"
        self.foto = self.raiz / "foto.png"
        self.foto.write_bytes(PNG)
        self.foto2 = self.raiz / "foto2.png"
        self.foto2.write_bytes(PNG2)

    def tearDown(self):
        self.tmp.cleanup()

    def registrar(self, **kw):
        base = dict(pasta_referencias=self.ref, arquivos=[self.foto], slug="rascunho-x", titulo="Rascunho X", origem="obra_do_autor",
                    descricao="Um desenho de teste.", recebida="2026-09-24 20:24")
        base.update(kw)
        return r.registrar(**base)


class TestRegistrar(Base):
    def test_cria_pasta_copia_nota_indice_e_confere_hash(self):
        destino, nomes = self.registrar()
        self.assertEqual(destino.name, "2026-09-24_rascunho-x")
        self.assertEqual(nomes[0][0], "rascunho-x.png")
        self.assertEqual((destino / "rascunho-x.png").read_bytes(), PNG)
        nota = (destino / "Rascunho X.md").read_text(encoding="utf-8")
        self.assertIn("tipo: referencia", nota)
        self.assertIn("origem: obra_do_autor", nota)
        self.assertIn(r.sha256_bytes(PNG), nota)
        self.assertIn("![[rascunho-x.png]]", nota)
        indice = (self.ref / r.NOME_INDICE).read_text(encoding="utf-8")
        self.assertIn("[[Rascunho X]]", indice)
        self.assertEqual(r.verificar_integridade(self.ref), [])

    def test_varios_arquivos_recebem_sufixo(self):
        destino, nomes = self.registrar(arquivos=[self.foto, self.foto2])
        self.assertEqual([n for n, _ in nomes], ["rascunho-x-1.png", "rascunho-x-2.png"])

    def test_duplicata_por_hash_e_pasta_existente_sao_recusadas(self):
        self.registrar()
        with self.assertRaises(r.ErroReferencia) as ctx:
            self.registrar(slug="outro-nome", titulo="Outro")
        self.assertIn("já está arquivada", str(ctx.exception))
        with self.assertRaises(r.ErroReferencia):
            self.registrar(arquivos=[self.foto2], slug="rascunho-x")           # pasta já existe
        with self.assertRaises(r.ErroReferencia):
            self.registrar(arquivos=[self.foto2, self.foto2], slug="dup")       # remessa com arquivos idênticos

    def test_entradas_invalidas(self):
        casos = [
            dict(slug="../fuga"), dict(slug="Maiuscula"), dict(slug="a"), dict(slug="x/y"), dict(slug=""),
            dict(origem="ninguem"), dict(titulo="  "), dict(descricao=""), dict(arquivos=[]),
            dict(arquivos=[self.raiz / "nao_existe.png"]), dict(recebida="ontem"),
        ]
        for caso in casos:
            with self.subTest(caso=str(caso)[:60]):
                with self.assertRaises(r.ErroReferencia):
                    self.registrar(**caso)
        self.assertFalse(self.ref.exists() and any(self.ref.iterdir()), "falha não pode deixar pasta pela metade")

    def test_extensao_vazio_e_grande_demais(self):
        txt = self.raiz / "x.txt"
        txt.write_text("a", encoding="utf-8")
        vazio = self.raiz / "v.png"
        vazio.write_bytes(b"")
        for arq in (txt, vazio):
            with self.subTest(arq=arq.name):
                with self.assertRaises(r.ErroReferencia):
                    self.registrar(arquivos=[arq])
        original = r.TAMANHO_MAXIMO
        r.TAMANHO_MAXIMO = 3
        try:
            with self.assertRaises(r.ErroReferencia):
                self.registrar()
        finally:
            r.TAMANHO_MAXIMO = original

    def test_titulo_com_caracteres_de_arquivo_invalidos(self):
        destino, _ = self.registrar(titulo='Rascunho: "A/B"?')
        self.assertTrue((destino / "Rascunho AB.md").exists())
        with self.assertRaises(r.ErroReferencia):
            r.nome_de_arquivo_seguro('///???')

    def test_indice_e_idempotente(self):
        self.registrar()
        self.assertFalse(r.atualizar_indice(self.ref, "Rascunho X", "Rascunho X", "obra_do_autor", "2026-09-24", ""))
        self.assertEqual((self.ref / r.NOME_INDICE).read_text(encoding="utf-8").count("[[Rascunho X]]"), 1)

    def test_nota_nao_inclui_caminho_absoluto_da_maquina(self):
        destino, _ = self.registrar()
        nota = (destino / "Rascunho X.md").read_text(encoding="utf-8")
        self.assertNotIn(self.tmp.name, nota)
        self.assertNotIn("C:\\Users", nota)


class TestIntegridade(Base):
    def test_detecta_alteracao_ausencia_e_imagem_sem_nota(self):
        destino, _ = self.registrar()
        self.assertEqual(r.verificar_integridade(self.ref), [])
        (destino / "rascunho-x.png").write_bytes(PNG2)
        self.assertTrue(any("hash diverge" in p for p in r.verificar_integridade(self.ref)))
        (destino / "rascunho-x.png").unlink()
        self.assertTrue(any("arquivo ausente" in p for p in r.verificar_integridade(self.ref)))
        (destino / "solta.jpg").write_bytes(PNG)
        self.assertTrue(any("sem nota de metadados" in p for p in r.verificar_integridade(self.ref)))

    def test_pasta_inexistente(self):
        self.assertTrue(r.verificar_integridade(self.raiz / "nada"))

    def test_referencias_reais_do_cofre_estao_integras(self):
        pasta = r.COFRE_PADRAO / "Referências"
        if not pasta.is_dir():
            self.skipTest("cofre local não existe nesta máquina")
        self.assertEqual(r.verificar_integridade(pasta), [])

    def test_nota_arquivada_no_espelho_do_repositorio(self):
        raiz = Path(__file__).resolve().parent.parent
        self.assertTrue(r.nota_arquivada("Rascunho FAMÍLIA (autor)", raiz))
        self.assertFalse(r.nota_arquivada("Nota que não existe", raiz))


class TestSessao(Base):
    def escrever(self, *linhas):
        arq = self.raiz / f"{SESSAO}.jsonl"
        arq.write_text(registro(*linhas), encoding="utf-8")
        return arq

    def test_lista_imagens_de_mensagem_e_de_anexo_e_ignora_o_resto(self):
        arq = self.escrever(
            mensagem([], "sem imagem"),
            mensagem([(PNG, "image/png"), (PNG2, "image/png")], "Segue o rascunho"),
            {"sessionId": SESSAO, "attachment": {"type": "queued_command", "prompt": [
                {"type": "text", "text": "SEGUEM REFERENCIAS"}, {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": b64(PNG)}}]}},
            mensagem([(PNG, "image/png")], "resposta do assistente", papel="assistant"),
            {"sessionId": SESSAO, "message": {"role": "user", "content": [{"type": "tool_result", "content": [
                {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64(PNG)}}]}]}},
        )
        imagens = r.listar_imagens(arq, SESSAO)
        self.assertEqual([(i["linha"], i["indice"], i["origem"]) for i in imagens], [(1, 1, "mensagem"), (1, 2, "mensagem"), (2, 1, "anexo")])
        self.assertEqual(imagens[0]["sha256"], r.sha256_bytes(PNG))
        self.assertIn("Segue o rascunho", imagens[0]["texto"])
        self.assertIn("SEGUEM REFERENCIAS", imagens[2]["texto"])
        self.assertEqual(len(r.listar_imagens(arq, SESSAO, ultimas=1)), 1)

    def test_recusa_registro_de_outra_sessao(self):
        arq = self.escrever(mensagem([(PNG, "image/png")], "x", sessao="00000000-aaaa-bbbb-cccc-000000000000"))
        with self.assertRaises(r.ErroReferencia):
            r.listar_imagens(arq, SESSAO)

    def test_extrai_bytes_exatos_e_valida_indices(self):
        arq = self.escrever(mensagem([(PNG, "image/png"), (PNG2, "image/jpeg")], "duas"))
        saida, h = r.extrair_imagem(arq, SESSAO, 0, 2, self.raiz)
        self.assertEqual(saida.read_bytes(), PNG2)
        self.assertEqual((saida.suffix, h), (".jpg", r.sha256_bytes(PNG2)))
        for linha, indice in ((0, 0), (0, 3), (9, 1)):
            with self.subTest(linha=linha, indice=indice):
                with self.assertRaises(r.ErroReferencia):
                    r.extrair_imagem(arq, SESSAO, linha, indice, self.raiz)

    def test_base64_corrompido_e_tipo_nao_suportado(self):
        ruim = {"sessionId": SESSAO, "message": {"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": "###nao-e-base64###"}}]}}
        estranho = mensagem([(PNG, "application/pdf")])
        arq = self.escrever(ruim, estranho)
        self.assertEqual(r.listar_imagens(arq, SESSAO)[0]["mime"], "application/pdf")   # lista, mas...
        with self.assertRaises(r.ErroReferencia):
            r.extrair_imagem(arq, SESSAO, 0, 1, self.raiz)                               # ...não extrai o corrompido
        with self.assertRaises(r.ErroReferencia):
            r.extrair_imagem(arq, SESSAO, 1, 1, self.raiz)                               # ...nem o tipo não suportado

    def test_id_de_sessao_nao_aceita_caminho(self):
        for ruim in ("../x", "..\\x", "", "abc", "a/b" * 5, "cc5d1df4-9a8d;rm"):
            with self.subTest(ruim=ruim):
                with self.assertRaises(r.ErroReferencia):
                    r.caminho_da_sessao(ruim, self.raiz)
        with self.assertRaises(r.ErroReferencia):
            r.caminho_da_sessao(SESSAO, self.raiz)                                        # válido, mas o arquivo não existe
        self.escrever(mensagem([]))
        self.assertTrue(r.caminho_da_sessao(SESSAO, self.raiz).is_file())

    def test_captura_ponta_a_ponta_pela_linha_de_comando(self):
        self.escrever(mensagem([(PNG, "image/png")], "Segue o rascunho"))
        cofre = self.raiz / "cofre"
        (cofre).mkdir()
        cod = r.principal(["--cofre", str(cofre), "--registros", str(self.raiz), "capturar", "--sessao", SESSAO, "--linha", "0",
                           "--slug", "rascunho-cli", "--titulo", "Rascunho CLI", "--origem", "obra_do_autor",
                           "--descricao", "Desenho de teste.", "--recebida", "2026-09-25 08:00"])
        self.assertEqual(cod, 0)
        self.assertEqual(r.principal(["--cofre", str(cofre), "verificar"]), 0)
        self.assertEqual(r.principal(["--cofre", str(cofre), "--registros", str(self.raiz), "capturar", "--sessao", SESSAO, "--linha", "0",
                                      "--slug", "de-novo", "--titulo", "De novo", "--origem", "obra_do_autor", "--descricao", "x"]), 2)   # duplicata
        self.assertEqual(r.principal(["--cofre", str(cofre), "--registros", str(self.raiz), "listar", "--sessao", "../x"]), 2)


if __name__ == "__main__":
    unittest.main()
