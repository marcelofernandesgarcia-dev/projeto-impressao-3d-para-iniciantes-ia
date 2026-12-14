import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import app_web  # noqa: E402


import diagnostico  # noqa: E402


class TestAppWeb(unittest.TestCase):
    def setUp(self):
        self.cfg = app_web.carregar_cfg()

    def test_guardrail_reprova_parede_fina_e_oferece_autocorrecao(self):
        erros = app_web.validar_guardrails_preventivos(
            {"comprimento": 60, "largura": 30, "espessura": 3, "parede_mm": 0.8, "altura_relevo": 0.8},
            self.cfg,
        )
        self.assertEqual(len(erros), 1)
        self.assertEqual(erros[0]["regra"], "parede_minima")
        self.assertEqual(erros[0]["autocorrecao"]["valor"], 1.2)

    def test_guardrail_reprova_volume_acima_180(self):
        erros = app_web.validar_guardrails_preventivos(
            {"comprimento": 185, "largura": 30, "espessura": 3, "parede_mm": 2.0, "altura_relevo": 0.8},
            self.cfg,
        )
        self.assertEqual(len(erros), 1)
        self.assertEqual(erros[0]["regra"], "volume_impressora")

    def test_guardrail_aprova_parametros_seguros(self):
        erros = app_web.validar_guardrails_preventivos(
            {"comprimento": 60, "largura": 30, "espessura": 3, "parede_mm": 2.0, "altura_relevo": 0.8},
            self.cfg,
        )
        self.assertEqual(erros, [])

    def test_payload_config_inclui_presets_e_folgas(self):
        payload = app_web.montar_payload_config(self.cfg)
        self.assertEqual(len(payload["presets_resistencia"]), 3)
        self.assertEqual(len(payload["perfis_objetivo"]), 4)
        self.assertIn("close", payload["folgas_encaixe_mm"])

    def test_sintomas_diagnostico_disponiveis(self):
        self.assertEqual(len(diagnostico.SINTOMAS_FISICOS), 4)


if __name__ == "__main__":
    unittest.main()
