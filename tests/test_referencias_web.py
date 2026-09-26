"""Testes das partes puras de scripts/referencias_web.py (sem rede)."""
import io
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import referencias  # noqa: E402
import referencias_web as rw  # noqa: E402


def item(**k):
    base = {"fonte": "makerworld", "cor": "uma-cor", "id": "123-cable-organizer", "titulo": "Cable | Organizer `x`", "autor": "Ana", "img": "model/US1/design/a.jpg", "busca": "cable organizer"}
    base.update(k)
    return base


def png_bytes(lado):
    b = io.BytesIO()
    Image.new("RGB", (lado, lado), (200, 30, 30)).save(b, "PNG")
    return b.getvalue()


class TestReferenciasWeb(unittest.TestCase):
    def test_urls_por_fonte(self):
        self.assertEqual(rw.url_pagina(item()), "https://makerworld.com/en/models/123-cable-organizer")
        self.assertIn("resize,w_800", rw.url_imagem(item()))
        p = item(fonte="pinterest", id="99", img="474x/ab/cd/x.jpg")
        self.assertEqual(rw.url_pagina(p), "https://br.pinterest.com/pin/99/")
        self.assertEqual(rw.url_imagem(p), "https://i.pinimg.com/736x/ab/cd/x.jpg")

    def test_nome_de_arquivo_seguro(self):
        self.assertEqual(rw.nome_arquivo(3, item(id="A b/c?")), "03_uma-cor_makerworld_a-b-c.jpg")

    def test_validar_item_recusa_campo_faltando_e_valor_invalido(self):
        with self.assertRaises(rw.ErroReferenciaWeb):
            rw.validar_item(item(titulo=""))
        with self.assertRaises(rw.ErroReferenciaWeb):
            rw.validar_item(item(cor="preto"))
        with self.assertRaises(rw.ErroReferenciaWeb):
            rw.validar_item(item(fonte="outra"))
        rw.validar_item(item())

    def test_preparar_jpeg_aceita_imagem_e_recusa_lixo_e_miniatura(self):
        dados, l, a = rw.preparar_jpeg(png_bytes(400))
        self.assertEqual((l, a), (400, 400))
        with self.assertRaises(rw.ErroReferenciaWeb):
            rw.preparar_jpeg(b"<html>bloqueado</html>")
        with self.assertRaises(rw.ErroReferenciaWeb):
            rw.preparar_jpeg(png_bytes(50))

    def test_nota_e_lida_pela_verificacao_de_integridade_do_cofre(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            jpeg, l, a = rw.preparar_jpeg(png_bytes(300))
            (pasta / rw.TEMAS[1][0]).mkdir()
            (pasta / rw.TEMAS[1][0] / "01_uma-cor_makerworld_x.jpg").write_bytes(jpeg)
            reg = {"arquivo": "01_uma-cor_makerworld_x.jpg", "fonte": "makerworld", "cor": "uma-cor", "id": "x", "titulo": "Cable | Organizer `x`",
                   "autor": "Ana", "busca": "cable organizer", "url": "https://makerworld.com/en/models/x", "sha256": rw.sha256_bytes(jpeg)}
            (pasta / "Referências web - teste.md").write_text(rw.montar_nota(1, [reg]), encoding="utf-8")
            self.assertEqual(referencias.verificar_integridade(pasta), [])
            (pasta / rw.TEMAS[1][0] / "01_uma-cor_makerworld_x.jpg").write_bytes(jpeg + b"0")
            self.assertTrue(any("hash diverge" in p for p in referencias.verificar_integridade(pasta)))

    def test_celula_remove_separadores(self):
        self.assertEqual(rw.celula("a|b`c\nd"), "a b c d")

    def test_indice_geral_conta_por_cor(self):
        regs = [{"cor": "uma-cor"}, {"cor": "multicolor"}, {"cor": "multicolor"}]
        texto = rw.montar_indice_geral({1: regs})
        self.assertIn("| [[Referências web - Acessórios de Organização]] | 1 | 2 | 3 |", texto)

    def test_todos_os_22_temas_definidos(self):
        self.assertEqual(sorted(rw.TEMAS), list(range(1, 23)))


if __name__ == "__main__":
    unittest.main()
