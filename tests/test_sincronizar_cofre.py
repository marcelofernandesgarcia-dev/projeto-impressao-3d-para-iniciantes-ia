"""Testes da sincronização do cofre e da regra de privacidade das imagens de referência."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import sincronizar_cofre as sc  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent


def escrever(pasta, relativo, conteudo=b"x"):
    alvo = Path(pasta) / relativo
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.write_bytes(conteudo if isinstance(conteudo, bytes) else conteudo.encode("utf-8"))
    return alvo


class TestRegraDeImagem(unittest.TestCase):
    def test_imagem_dentro_de_referencias_e_privada(self):
        for rel in ("Referências/a/x.png", "Referências/x.JPG", "referências/a/b/x.webp", "Referências/a/x.jpeg",
                    "Referências/a/x.heic"):
            with self.subTest(rel=rel):
                self.assertTrue(sc.e_imagem_privada(rel))

    def test_nota_e_imagem_fora_de_referencias_nao_sao(self):
        for rel in ("Referências/a/nota.md", "Referências/00 Índice.md", "Modelos/x.png", "x.png", "Referências.png",
                    "Referências/a/x.pdf"):
            with self.subTest(rel=rel):
                self.assertFalse(sc.e_imagem_privada(rel))


class TestSincronizar(unittest.TestCase):
    def test_copia_notas_e_nunca_as_imagens(self):
        with tempfile.TemporaryDirectory() as tmp:
            origem, destino = Path(tmp) / "o", Path(tmp) / "d"
            escrever(origem, "MOC.md", "moc")
            escrever(origem, "Referências/2026_x/nota.md", "nota")
            escrever(origem, "Referências/2026_x/foto.png", b"\x89PNG segredo")
            escrever(origem, "Referências/2026_x/foto2.jpg", b"jpg segredo")
            r = sc.sincronizar(origem, destino)
            self.assertEqual(r["copiados"], 2)
            self.assertEqual(r["imagens_privadas_ignoradas"], 2)
            self.assertTrue((destino / "MOC.md").exists())
            self.assertTrue((destino / "Referências/2026_x/nota.md").exists())
            self.assertFalse((destino / "Referências/2026_x/foto.png").exists())
            self.assertFalse((destino / "Referências/2026_x/foto2.jpg").exists())

    def test_remove_imagem_que_ja_estava_no_destino_sem_tocar_na_origem(self):
        with tempfile.TemporaryDirectory() as tmp:
            origem, destino = Path(tmp) / "o", Path(tmp) / "d"
            escrever(origem, "Referências/x/foto.png", b"orig")
            escrever(destino, "Referências/x/foto.png", b"copia antiga")
            r = sc.sincronizar(origem, destino)
            self.assertEqual(r["imagens_privadas_removidas_do_destino"], 1)
            self.assertFalse((destino / "Referências/x/foto.png").exists())
            self.assertEqual((origem / "Referências/x/foto.png").read_bytes(), b"orig")

    def test_e_idempotente_e_atualiza_arquivo_alterado(self):
        with tempfile.TemporaryDirectory() as tmp:
            origem, destino = Path(tmp) / "o", Path(tmp) / "d"
            escrever(origem, "a.md", "1")
            self.assertEqual(sc.sincronizar(origem, destino)["copiados"], 1)
            r = sc.sincronizar(origem, destino)
            self.assertEqual((r["copiados"], r["iguais"]), (0, 1))
            escrever(origem, "a.md", "2")
            self.assertEqual(sc.sincronizar(origem, destino)["copiados"], 1)
            self.assertEqual((destino / "a.md").read_text(encoding="utf-8"), "2")

    def test_nao_apaga_outros_arquivos_do_destino(self):
        with tempfile.TemporaryDirectory() as tmp:
            origem, destino = Path(tmp) / "o", Path(tmp) / "d"
            escrever(origem, "a.md", "a")
            escrever(destino, "so_no_destino.md", "fica")
            sc.sincronizar(origem, destino)
            self.assertTrue((destino / "so_no_destino.md").exists())

    def test_origem_invalida_e_mesma_pasta(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(sc.ErroSincronizacao):
                sc.sincronizar(Path(tmp) / "nao_existe", Path(tmp) / "d")
            with self.assertRaises(sc.ErroSincronizacao):
                sc.sincronizar(tmp, tmp)
            self.assertEqual(sc.principal(["--origem", str(Path(tmp) / "nao_existe"), "--destino", str(Path(tmp) / "d")]), 2)

    def test_pasta_vazia_nao_quebra(self):
        with tempfile.TemporaryDirectory() as tmp:
            origem = Path(tmp) / "o"
            origem.mkdir()
            self.assertEqual(sc.sincronizar(origem, Path(tmp) / "d")["copiados"], 0)


class TestRepositorio(unittest.TestCase):
    """O repositório nunca pode rastrear imagem de referência (nomes de familiares, imagens de IA)."""

    def test_gitignore_cobre_as_imagens_de_referencias(self):
        texto = (RAIZ / ".gitignore").read_text(encoding="utf-8")
        for padrao in ("cofre-obsidian/Referências/**/*.png", "cofre-obsidian/Referências/**/*.jpg",
                       "cofre-obsidian/Referências/**/*.jpeg", "cofre-obsidian/Referências/**/*.webp"):
            self.assertIn(padrao, texto)

    def test_nenhuma_imagem_de_referencia_e_rastreada_pelo_git(self):
        try:
            saida = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "cofre-obsidian"], cwd=RAIZ,
                                   capture_output=True, text=True, encoding="utf-8", timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            self.skipTest("git indisponível")
        if saida.returncode != 0:
            self.skipTest("não é um repositório git")
        imagens = [l for l in saida.stdout.splitlines() if sc.e_imagem_privada(Path(l).relative_to("cofre-obsidian"))]
        self.assertEqual(imagens, [], "imagem de referência rastreada pelo Git")


if __name__ == "__main__":
    unittest.main()
