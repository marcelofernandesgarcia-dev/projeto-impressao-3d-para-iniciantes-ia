"""Testes de scripts/estudar_3mf.py com 3MF sintético (sem arquivos de terceiros)."""
import io
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import estudar_3mf as e3  # noqa: E402

MODELO = """<?xml version='1.0' encoding='UTF-8'?>
<model xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" unit="millimeter">
 <metadata name="Title">Peça de teste</metadata>
 <metadata name="Designer">Autora</metadata>
 <metadata name="License">CC0</metadata>
 <metadata name="Description">&amp;lt;p&amp;gt;Chaveiro &amp;lt;b&amp;gt;simples&amp;lt;/b&amp;gt;&amp;lt;/p&amp;gt;</metadata>
 <resources>
  <object id="1" type="model"><mesh>
   <vertices><vertex x="0" y="0" z="0"/><vertex x="10" y="0" z="0"/><vertex x="0" y="20" z="0"/><vertex x="0" y="0" z="5"/></vertices>
   <triangles><triangle v1="0" v2="1" v3="2"/><triangle v1="0" v2="1" v3="3"/></triangles></mesh></object>
 </resources>
 <build><item objectid="1" transform="2 0 0 0 2 0 0 0 2 10 10 0" printable="1"/></build>
</model>"""
AJUSTES = """<?xml version="1.0"?><config>
 <object id="1"><metadata key="name" value="peca.stl"/><metadata key="extruder" value="1"/><metadata key="enable_support" value="1"/>
  <part id="1" subtype="normal_part"><metadata key="name" value="corpo"/><metadata key="extruder" value="1"/></part>
  <part id="2" subtype="negative_part"><metadata key="name" value="furo"/></part></object>
 <plate><metadata key="plater_id" value="1"/><model_instance><metadata key="object_id" value="1"/></model_instance></plate></config>"""
CAMADAS = """<?xml version="1.0"?><custom_gcodes_per_layer><plate><plate_info id="1"/>
 <layer top_z="2.6" type="2" extruder="1" color="#FFFFFF" extra="" gcode="M600"/></plate></custom_gcodes_per_layer>"""


def fazer_3mf(caminho, com_camadas=False):
    with zipfile.ZipFile(caminho, "w") as z:
        z.writestr("3D/3dmodel.model", MODELO)
        z.writestr("Metadata/model_settings.config", AJUSTES)
        z.writestr("Metadata/project_settings.config", json.dumps({"layer_height": "0.2", "wall_loops": "2", "filament_colour": ["#FFFFFF"]}))
        if com_camadas:
            z.writestr("Metadata/custom_gcode_per_layer.xml", CAMADAS)


class TestEstudar3mf(unittest.TestCase):
    def test_texto_simples_remove_html_escapado_duas_vezes(self):
        self.assertEqual(e3.texto_simples("&amp;lt;p&amp;gt;Chaveiro &amp;lt;b&amp;gt;simples&amp;lt;/b&amp;gt;&amp;lt;/p&amp;gt;"), "Chaveiro simples")
        self.assertTrue(e3.texto_simples("x" * 900).endswith("..."))
        self.assertEqual(e3.texto_simples(None), "")

    def test_escala_da_transformacao(self):
        self.assertEqual(e3.escala_da_transformacao("2 0 0 0 2 0 0 0 2 1 1 1"), 2.0)
        self.assertIsNone(e3.escala_da_transformacao(None))
        self.assertIsNone(e3.escala_da_transformacao("1 2 3"))

    def test_estudo_completo_de_um_3mf_sintetico(self):
        with tempfile.TemporaryDirectory() as tmp:
            arq = Path(tmp) / "t.3mf"
            fazer_3mf(arq, com_camadas=True)
            r = e3.estudar(arq)
        self.assertEqual(r["metadados"]["License"], "CC0")
        self.assertEqual(r["metadados"]["Description"], "Chaveiro simples")
        self.assertEqual(r["itens_de_construcao"][0]["escala"], 2.0)
        obj = r["objetos"][0]
        self.assertEqual([p["tipo"] for p in obj["partes"]], ["peça normal", "peça negativa"])
        self.assertEqual(obj["sobrescritas"], {"enable_support": "1"})
        self.assertEqual(r["configuracoes"]["layer_height"], "0.2")
        self.assertEqual(r["codigo_por_camada"][0]["altura_mm"], "2.6")
        self.assertEqual(r["codigo_por_camada"][0]["codigo"], "M600")
        malha = r["malhas"][0]
        self.assertEqual((malha["triangulos"], malha["caixa_mm"]), (2, [10.0, 20.0, 5.0]))

    def test_sem_codigo_por_camada_e_none(self):
        with tempfile.TemporaryDirectory() as tmp:
            arq = Path(tmp) / "t.3mf"
            fazer_3mf(arq)
            self.assertIsNone(e3.estudar(arq)["codigo_por_camada"])

    def test_erros_sao_claros(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(e3.ErroTresMF):
                e3.estudar(Path(tmp) / "nao_existe.3mf")
            ruim = Path(tmp) / "ruim.3mf"
            ruim.write_bytes(b"isto nao e zip")
            with self.assertRaises(e3.ErroTresMF):
                e3.estudar(ruim)
            vazio = Path(tmp) / "vazio.3mf"
            with zipfile.ZipFile(vazio, "w") as z:
                z.writestr("qualquer.txt", "x")
            with self.assertRaises(e3.ErroTresMF):
                e3.estudar(vazio)

    def test_resumo_em_texto_traz_licenca_e_partes(self):
        with tempfile.TemporaryDirectory() as tmp:
            arq = Path(tmp) / "t.3mf"
            fazer_3mf(arq)
            texto = e3.resumo_em_texto(e3.estudar(arq))
        self.assertIn("Licença: CC0", texto)
        self.assertIn("peça negativa 'furo'", texto)


if __name__ == "__main__":
    unittest.main()
