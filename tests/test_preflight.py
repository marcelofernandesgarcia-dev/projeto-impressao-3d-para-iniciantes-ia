import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import preflight  # noqa: E402


def carregar_cfg():
    return json.loads((RAIZ / "config" / "projeto.json").read_text(encoding="utf-8"))


class TestPreflight(unittest.TestCase):
    def setUp(self):
        self.cfg = carregar_cfg()

    def test_calcula_camada_pausa_padrao_020(self):
        self.assertEqual(preflight.calcular_camada_pausa(2.4, 0.20), 12)
        self.assertEqual(preflight.calcular_camada_pausa(2.6, 0.20), 13)

    def test_camada_pausa_rejeita_valores_invalidos(self):
        with self.assertRaises(ValueError):
            preflight.calcular_camada_pausa(0, 0.20)
        with self.assertRaises(ValueError):
            preflight.calcular_camada_pausa(2.4, 0)

    def test_gera_cartao_com_pausa_e_sem_suporte(self):
        cartao = preflight.gerar_cartao_preflight(
            modelo="chaveiro_robozinho_placa_v2",
            medidas_mm=[44.0, 50.0, 3.2],
            balanco_mm2=0.0,
            cfg=self.cfg,
            altura_troca_mm=2.4,
            altura_camada_mm=0.20,
        )
        self.assertEqual(cartao["impressora"], "Bambu Lab A1 mini")
        self.assertFalse(cartao["suporte"]["necessario"])
        self.assertIsNotNone(cartao["pausa_cor"])
        self.assertEqual(cartao["pausa_cor"]["camada"], 12)
        self.assertIn("camada 12", cartao["pausa_cor"]["instrucao"])
        self.assertEqual(len(cartao["checklist"]), 3)

    def test_gera_cartao_com_suporte_quando_balanco_alto(self):
        cartao = preflight.gerar_cartao_preflight(
            modelo="suporte_teste",
            medidas_mm=[50.0, 50.0, 30.0],
            balanco_mm2=15.0,
            cfg=self.cfg,
        )
        self.assertTrue(cartao["suporte"]["necessario"])
        self.assertIsNone(cartao["pausa_cor"])


if __name__ == "__main__":
    unittest.main()
