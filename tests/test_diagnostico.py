import json
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

import diagnostico  # noqa: E402
import regras  # noqa: E402


class TestDiagnostico(unittest.TestCase):
    def test_carrega_erros_ebook(self):
        erros = diagnostico.carregar_erros_ebook(RAIZ / "ebook" / "erros.json")
        self.assertGreater(len(erros), 0)
        self.assertIn("titulo", erros[0])

    def test_atualiza_folgas_em_copia_valida_config(self):
        orig = (RAIZ / "config" / "projeto.json").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            cfg_tmp = Path(tmp) / "projeto.json"
            cfg_tmp.write_text(orig, encoding="utf-8")
            novas = {"press": 0.12, "close": 0.22, "slide": 0.32, "loose": 0.42}
            salvas = diagnostico.atualizar_folgas_projeto(cfg_tmp, novas)
            self.assertEqual(salvas, novas)
            lido = json.loads(cfg_tmp.read_text(encoding="utf-8"))
            self.assertEqual(lido["regras"]["folga_encaixe_mm"], 0.22)

    def test_rejeita_folgas_fora_de_ordem(self):
        orig = (RAIZ / "config" / "projeto.json").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            cfg_tmp = Path(tmp) / "projeto.json"
            cfg_tmp.write_text(orig, encoding="utf-8")
            with self.assertRaises(regras.ErroConfiguracao):
                diagnostico.atualizar_folgas_projeto(
                    cfg_tmp, {"press": 0.30, "close": 0.20, "slide": 0.35, "loose": 0.40}
                )


if __name__ == "__main__":
    unittest.main()
