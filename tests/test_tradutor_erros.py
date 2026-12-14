import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import tradutor_erros  # noqa: E402


def carregar_cfg():
    return json.loads((RAIZ / "config" / "projeto.json").read_text(encoding="utf-8"))


class TestTradutorErros(unittest.TestCase):
    def setUp(self):
        self.cfg = carregar_cfg()

    def test_traduz_parede_fina_com_autocorrecao(self):
        res = tradutor_erros.traduzir_falha("[peca] parede com 0.8 mm abaixo do mínimo", self.cfg)
        self.assertEqual(res["regra"], "parede_minima")
        self.assertIn("0.4 mm", res["o_que_aconteceu"])
        self.assertIn("1.2 mm", res["como_resolver"])
        self.assertIsNotNone(res["autocorrecao"])
        self.assertEqual(res["autocorrecao"]["valor"], 1.2)

    def test_traduz_camada_cor_fina(self):
        res = tradutor_erros.traduzir_falha(
            "[cor] camada de cor: camada de cor com 0.4 mm, abaixo do mínimo de 0.8 mm",
            self.cfg,
        )
        self.assertEqual(res["regra"], "camada_cor")
        self.assertEqual(res["autocorrecao"]["valor"], 0.8)

    def test_traduz_volume_excedido(self):
        res = tradutor_erros.traduzir_falha(
            "[peca] volume: mede 181 x 40 x 5 mm, excede 180 x 180 x 180 mm",
            self.cfg,
        )
        self.assertEqual(res["regra"], "volume_impressora")
        self.assertIn("180×180×180", res["o_que_aconteceu"])
        self.assertEqual(res["autocorrecao"]["valor"], 180)

    def test_traduz_balanco_sem_autocorrecao(self):
        res = tradutor_erros.traduzir_falha("[tudo/manifold] 191.3 mm2 de faces suspensas além de 45 graus", self.cfg)
        self.assertEqual(res["regra"], "balanco")
        self.assertIsNone(res["autocorrecao"])

    def test_traduz_generico_quando_desconhecido(self):
        res = tradutor_erros.traduzir_falha("erro inesperado XYZ", self.cfg)
        self.assertEqual(res["regra"], "generico")
        self.assertIn("XYZ", res["como_resolver"])


if __name__ == "__main__":
    unittest.main()
