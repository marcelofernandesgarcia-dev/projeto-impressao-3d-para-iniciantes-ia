import io
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import fatiamento  # noqa: E402

# Trecho real do slice_info.config gerado pelo Bambu Studio 02.08.04.57 (placa de teste, A1 mini).
XML_FATIADO = """<?xml version="1.0" encoding="UTF-8"?>
<config>
  <header><header_item key="X-BBL-Client-Version" value="02.08.04.57"/></header>
  <plate>
    <metadata key="index" value="1"/>
    <metadata key="nozzle_diameters" value="0.4"/>
    <metadata key="prediction" value="1938"/>
    <metadata key="weight" value="18.73"/>
    <metadata key="support_used" value="false"/>
    <filament id="1" type="PLA" used_m="6.18" used_g="18.73"/>
  </plate>
</config>"""

XML_SO_CABECALHO = """<?xml version="1.0" encoding="UTF-8"?>
<config><header><header_item key="X-BBL-Client-Version" value="02.08.04.57"/></header></config>"""


def criar_3mf(pasta, xml=None, nome="slice_info.config"):
    caminho = Path(pasta) / "teste.3mf"
    with zipfile.ZipFile(caminho, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        if xml is not None:
            z.writestr(f"Metadata/{nome}", xml)
    return caminho


class TestInterpretar(unittest.TestCase):
    def test_le_tempo_peso_e_filamento(self):
        dados = fatiamento.interpretar_slice_info(XML_FATIADO)
        self.assertEqual(dados["tempo_total_s"], 1938)
        self.assertAlmostEqual(dados["peso_total_g"], 18.73)
        self.assertEqual(dados["filamentos"], [{"material": "PLA", "comprimento_m": 6.18, "peso_g": 18.73}])
        self.assertEqual(dados["bico_mm"], 0.4)
        self.assertFalse(dados["usa_suporte"])

    def test_erro_projeto_nao_fatiado(self):
        with self.assertRaisesRegex(fatiamento.ErroFatiamento, "não foi fatiado"):
            fatiamento.interpretar_slice_info(XML_SO_CABECALHO)

    def test_erro_xml_invalido(self):
        with self.assertRaises(fatiamento.ErroFatiamento):
            fatiamento.interpretar_slice_info("<config><plate>")

    def test_erro_campo_obrigatorio_ausente(self):
        sem_peso = XML_FATIADO.replace('<metadata key="weight" value="18.73"/>', "")
        with self.assertRaisesRegex(fatiamento.ErroFatiamento, "weight"):
            fatiamento.interpretar_slice_info(sem_peso)

    def test_erro_valor_nao_numerico(self):
        ruim = XML_FATIADO.replace('value="1938"', 'value="abc"')
        with self.assertRaisesRegex(fatiamento.ErroFatiamento, "prediction"):
            fatiamento.interpretar_slice_info(ruim)

    def test_borda_tempo_zero_e_invalido(self):
        with self.assertRaises(fatiamento.ErroFatiamento):
            fatiamento.interpretar_slice_info(XML_FATIADO.replace('value="1938"', 'value="0"'))

    def test_borda_peso_zero_e_aceito(self):
        dados = fatiamento.interpretar_slice_info(XML_FATIADO.replace('value="18.73"/>\n    <metadata key="support', 'value="0"/>\n    <metadata key="support'))
        self.assertEqual(dados["peso_total_g"], 0)

    def test_erro_peso_negativo(self):
        with self.assertRaises(fatiamento.ErroFatiamento):
            fatiamento.interpretar_slice_info(XML_FATIADO.replace('key="weight" value="18.73"', 'key="weight" value="-1"'))


class TestArquivo(unittest.TestCase):
    def test_le_3mf_fatiado(self):
        with tempfile.TemporaryDirectory() as pasta:
            dados = fatiamento.ler_3mf_fatiado(criar_3mf(pasta, XML_FATIADO))
        self.assertEqual(dados["tempo_total_s"], 1938)

    def test_erro_3mf_de_projeto_sem_dados_de_fatiamento(self):
        with tempfile.TemporaryDirectory() as pasta:
            with self.assertRaisesRegex(fatiamento.ErroFatiamento, "não foi fatiado"):
                fatiamento.ler_3mf_fatiado(criar_3mf(pasta, XML_SO_CABECALHO))

    def test_erro_zip_sem_slice_info(self):
        with tempfile.TemporaryDirectory() as pasta:
            with self.assertRaisesRegex(fatiamento.ErroFatiamento, "não encontrado"):
                fatiamento.ler_3mf_fatiado(criar_3mf(pasta, None))

    def test_erro_arquivo_inexistente(self):
        with self.assertRaisesRegex(fatiamento.ErroFatiamento, "não encontrado"):
            fatiamento.ler_3mf_fatiado("C:/nao/existe.3mf")

    def test_erro_arquivo_corrompido(self):
        with tempfile.TemporaryDirectory() as pasta:
            ruim = Path(pasta) / "ruim.3mf"
            ruim.write_bytes(b"isto nao e um zip")
            with self.assertRaisesRegex(fatiamento.ErroFatiamento, "corrompido"):
                fatiamento.ler_3mf_fatiado(ruim)


if __name__ == "__main__":
    unittest.main()
