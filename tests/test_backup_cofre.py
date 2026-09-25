"""Testes do backup do cofre (criar, verificar, restaurar, retenção)."""

import os
import sys
import tempfile
import unittest
import zipfile
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import backup_cofre as b  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)
        self.origem = self.raiz / "origem"
        self.destino = self.raiz / "backups"
        self.arquivo("Nota com acento é ç.md", "conteúdo")
        self.arquivo("Referências/2026_x/foto.png", b"\x89PNG imagem privada")
        self.arquivo("Modelos/Sub pasta/nota.md", "outra")
        self.agora = datetime(2026, 9, 25, 10, 0, 0)

    def tearDown(self):
        self.tmp.cleanup()

    def arquivo(self, rel, conteudo):
        p = self.origem / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(conteudo if isinstance(conteudo, bytes) else conteudo.encode("utf-8"))
        return p


class TestCriar(Base):
    def test_cria_zip_com_imagens_manifesto_e_verifica(self):
        zip_, m = b.criar_backup(self.origem, self.destino, self.agora)
        self.assertEqual(zip_.name, "cofre-impressao-3d_20260925-100000.zip")
        self.assertEqual((m["total_arquivos"], m["total_bytes"] > 0), (3, True))
        with zipfile.ZipFile(zip_) as z:
            nomes = z.namelist()
        self.assertIn("Impressão 3D/Referências/2026_x/foto.png", nomes)       # a imagem privada entra no backup
        self.assertIn("Impressão 3D/Nota com acento é ç.md", nomes)
        self.assertIn(b.NOME_MANIFESTO, nomes)
        self.assertEqual(b.verificar_backup(zip_), [])
        self.assertEqual([p.name for p in self.destino.iterdir() if p.suffix == ".tmp"], [])   # nenhum temporário sobra

    def test_recusa_origem_invalida_vazia_e_repeticao(self):
        with self.assertRaises(b.ErroBackup):
            b.criar_backup(self.raiz / "nao", self.destino)
        vazia = self.raiz / "vazia"
        vazia.mkdir()
        with self.assertRaises(b.ErroBackup):
            b.criar_backup(vazia, self.destino)
        b.criar_backup(self.origem, self.destino, self.agora)
        with self.assertRaises(b.ErroBackup):
            b.criar_backup(self.origem, self.destino, self.agora)                 # mesmo segundo
        with self.assertRaises(b.ErroBackup):
            b.criar_backup(self.origem, self.destino, self.agora + timedelta(seconds=1), manter=0)

    def test_ignora_arquivos_temporarios(self):
        self.arquivo("rascunho.tmp", "x")
        _, m = b.criar_backup(self.origem, self.destino, self.agora)
        self.assertNotIn("rascunho.tmp", [i["caminho"] for i in m["arquivos"]])

    def test_retencao_mantem_so_os_mais_recentes(self):
        for i in range(5):
            b.criar_backup(self.origem, self.destino, self.agora + timedelta(minutes=i), manter=3)
        nomes = sorted(p.name for p in self.destino.glob("*.zip"))
        self.assertEqual(len(nomes), 3)
        self.assertTrue(nomes[-1].endswith("100400.zip"))
        (self.destino / "meu-arquivo-pessoal.zip").write_bytes(b"x")              # não é nosso prefixo: nunca apagar
        b.aplicar_retencao(self.destino, 1)
        self.assertTrue((self.destino / "meu-arquivo-pessoal.zip").exists())


class TestVerificar(Base):
    def test_detecta_adulteracao_ausencia_extra_e_zip_quebrado(self):
        zip_, _ = b.criar_backup(self.origem, self.destino, self.agora)
        # adulteração: reescreve uma imagem dentro do zip
        adulterado = self.raiz / "adulterado.zip"
        with zipfile.ZipFile(zip_) as ent, zipfile.ZipFile(adulterado, "w") as sai:
            for nome in ent.namelist():
                dados = ent.read(nome)
                if nome.endswith("foto.png"):
                    dados += b"x"
                sai.writestr(nome, dados)
        self.assertTrue(any("hash diverge" in p for p in b.verificar_backup(adulterado)))
        faltando = self.raiz / "faltando.zip"
        with zipfile.ZipFile(zip_) as ent, zipfile.ZipFile(faltando, "w") as sai:
            for nome in ent.namelist():
                if not nome.endswith("foto.png"):
                    sai.writestr(nome, ent.read(nome))
        self.assertTrue(any("ausente" in p for p in b.verificar_backup(faltando)))
        extra = self.raiz / "extra.zip"
        with zipfile.ZipFile(zip_) as ent, zipfile.ZipFile(extra, "w") as sai:
            for nome in ent.namelist():
                sai.writestr(nome, ent.read(nome))
            sai.writestr("Impressão 3D/intruso.md", "x")
        self.assertTrue(any("fora do manifesto" in p for p in b.verificar_backup(extra)))
        quebrado = self.raiz / "quebrado.zip"
        quebrado.write_bytes(b"isto nao e um zip")
        self.assertTrue(b.verificar_backup(quebrado))
        self.assertTrue(b.verificar_backup(self.raiz / "nao_existe.zip"))

    def test_sem_manifesto(self):
        sem = self.raiz / "sem.zip"
        with zipfile.ZipFile(sem, "w") as z:
            z.writestr("Impressão 3D/a.md", "x")
        self.assertEqual(b.verificar_backup(sem), ["backup sem MANIFESTO.json"])


class TestRestaurar(Base):
    def test_restaura_identico_ao_original(self):
        zip_, m = b.criar_backup(self.origem, self.destino, self.agora)
        alvo = self.raiz / "restaurado"
        n = b.restaurar(zip_, alvo)
        self.assertEqual(n, 3)
        for item in m["arquivos"]:
            self.assertEqual(b.sha256_bytes((alvo / b.PASTA_NO_ZIP / item["caminho"]).read_bytes()), item["sha256"])

    def test_recusa_pasta_com_conteudo_e_backup_ruim(self):
        zip_, _ = b.criar_backup(self.origem, self.destino, self.agora)
        cheia = self.raiz / "cheia"
        cheia.mkdir()
        (cheia / "x.txt").write_text("x", encoding="utf-8")
        with self.assertRaises(b.ErroBackup):
            b.restaurar(zip_, cheia)
        ruim = self.raiz / "ruim.zip"
        ruim.write_bytes(b"nao")
        with self.assertRaises(b.ErroBackup):
            b.restaurar(ruim, self.raiz / "novo")
        self.assertFalse((self.raiz / "novo").exists() and any((self.raiz / "novo").iterdir()))

    def test_recusa_nomes_absolutos_de_unidade_e_com_ponto_ponto_na_extracao(self):
        # defesa em profundidade: mesmo que a verificação de manifesto seja contornada, a extração recusa o nome
        original = b.verificar_backup
        b.verificar_backup = lambda caminho: []
        try:
            for nome in ("/etc/x.txt", "C:/x.txt", "..\\fuga.txt", "../../fuga.txt", "Impressão 3D/../../fuga.txt"):
                with self.subTest(nome=nome):
                    mal = self.raiz / "m.zip"
                    with zipfile.ZipFile(mal, "w") as z:
                        z.writestr(nome, b"x")
                    with self.assertRaises(b.ErroBackup):
                        b.restaurar(mal, self.raiz / "alvo2")
                    mal.unlink()
                    self.assertFalse((self.raiz / "fuga.txt").exists())
        finally:
            b.verificar_backup = original

    def test_nome_com_caractere_invalido_vira_erro_claro(self):
        original = b.verificar_backup
        b.verificar_backup = lambda caminho: []
        try:
            mal = self.raiz / "c.zip"
            with zipfile.ZipFile(mal, "w") as z:
                z.writestr("Impressão 3D/nome<inválido>?.md", b"x")
            with self.assertRaises(b.ErroBackup):
                b.restaurar(mal, self.raiz / "alvo3")
        finally:
            b.verificar_backup = original

    def test_recusa_nome_que_escapa_da_pasta(self):
        malicioso = self.raiz / "mal.zip"
        import json
        manifesto = {"arquivos": [{"caminho": "../fuga.txt", "tamanho": 1, "sha256": b.sha256_bytes(b"x")}]}
        with zipfile.ZipFile(malicioso, "w") as z:
            z.writestr(b.NOME_MANIFESTO, json.dumps(manifesto))
            z.writestr(f"{b.PASTA_NO_ZIP}/../fuga.txt", b"x")
        with self.assertRaises(b.ErroBackup):
            b.restaurar(malicioso, self.raiz / "alvo")
        self.assertFalse((self.raiz / "alvo" / "fuga.txt").exists())
        self.assertFalse((self.raiz / "fuga.txt").exists())


class TestLinhaDeComando(Base):
    def test_ponta_a_ponta(self):
        self.assertEqual(b.principal(["criar", "--origem", str(self.origem), "--destino", str(self.destino)]), 0)
        zip_ = next(self.destino.glob("*.zip"))
        self.assertEqual(b.principal(["verificar", str(zip_)]), 0)
        self.assertEqual(b.principal(["restaurar", str(zip_), "--para", str(self.raiz / "r")]), 0)
        self.assertEqual(b.principal(["restaurar", str(zip_), "--para", str(self.raiz / "r")]), 2)     # já tem conteúdo
        self.assertEqual(b.principal(["criar", "--origem", str(self.raiz / "nao")]), 2)
        self.assertEqual(b.principal(["verificar", str(self.raiz / "nao.zip")]), 1)

    def test_cofre_real_gera_backup_verificavel(self):
        if not b.ORIGEM_PADRAO.is_dir():
            self.skipTest("cofre local não existe nesta máquina")
        zip_, m = b.criar_backup(b.ORIGEM_PADRAO, self.destino, self.agora)
        self.assertEqual(b.verificar_backup(zip_), [])
        self.assertTrue(any(i["caminho"].startswith("Referências/") and i["caminho"].endswith(".png") for i in m["arquivos"]))


if __name__ == "__main__":
    unittest.main()
