"""Testes da definição de cor do filamento nos projetos 3MF (scripts/definir_filamento_3mf.py)."""

import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import definir_filamento_3mf as d  # noqa: E402

CONFIG = json.dumps({"filament_colour": ["#D4D4D4"], "filament_multi_colour": ["#D4D4D4"], "filament_type": ["PLA"]})
OBJETOS = '<config><object id="2"><metadata key="name" value="x"/><metadata key="extruder" value="1"/></object></config>'


def projeto(caminho, objetos=OBJETOS, config=CONFIG):
    with zipfile.ZipFile(caminho, "w") as z:
        z.writestr("Metadata/project_settings.config", config)
        z.writestr("Metadata/model_settings.config", objetos)
        z.writestr("3D/3dmodel.model", "<model/>")


class TestAjustar(unittest.TestCase):
    def test_define_cor_e_mantem_tipo(self):
        cfg = json.loads(d.ajustar(CONFIG, "vermelho translucido"))
        self.assertEqual(cfg["filament_colour"], ["#E02020"])
        self.assertEqual(cfg["filament_type"], ["PLA"])
        self.assertIn("vermelho translucido", cfg["filament_notes"])

    def test_erros(self):
        with self.assertRaises(d.ErroFilamento):
            d.ajustar(CONFIG, "azul")
        with self.assertRaises(d.ErroFilamento):
            d.ajustar("{nao json", "preto")


class TestProcessar(unittest.TestCase):
    def test_reescreve_o_projeto_sem_perder_arquivos(self):
        with tempfile.TemporaryDirectory() as tmp:
            arq = Path(tmp) / "p.3mf"
            projeto(arq)
            d.processar(arq, "preto")
            with zipfile.ZipFile(arq) as z:
                self.assertEqual(sorted(z.namelist()), ["3D/3dmodel.model", "Metadata/model_settings.config", "Metadata/project_settings.config"])
                self.assertEqual(json.loads(z.read("Metadata/project_settings.config"))["filament_colour"], ["#000000"])
            self.assertEqual([p.name for p in Path(tmp).iterdir()], ["p.3mf"])       # nenhum temporário sobra

    def test_recusa_objeto_em_outro_filamento_ausente_e_nao_projeto(self):
        with tempfile.TemporaryDirectory() as tmp:
            dois = Path(tmp) / "dois.3mf"
            projeto(dois, objetos=OBJETOS.replace('value="1"', 'value="2"'))
            with self.assertRaises(d.ErroFilamento):
                d.processar(dois, "preto")
            with self.assertRaises(d.ErroFilamento):
                d.processar(Path(tmp) / "nao_existe.3mf", "preto")
            simples = Path(tmp) / "simples.3mf"
            with zipfile.ZipFile(simples, "w") as z:
                z.writestr("3D/3dmodel.model", "<model/>")
            with self.assertRaises(d.ErroFilamento):
                d.processar(simples, "preto")

    def test_linha_de_comando_devolve_2_em_erro(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(d.principal([str(Path(tmp) / "nao.json")]), 2)


if __name__ == "__main__":
    unittest.main()
