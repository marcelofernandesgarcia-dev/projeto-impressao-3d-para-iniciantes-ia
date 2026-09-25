"""Testes do plano de placas por cor (scripts/placas_3mf.py): leitura de STL, posicionamento na cama e escrita do 3MF."""

import json
import os
import struct
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import placas_3mf as p  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent


def escrever_stl(caminho, largura=10.0, altura=5.0):
    """Tetraedro binário mínimo com caixa largura x altura x 3."""
    v = [(0, 0, 0), (largura, 0, 0), (0, altura, 0), (0, 0, 3)]
    faces = [(0, 2, 1), (0, 1, 3), (1, 2, 3), (0, 3, 2)]
    dados = bytearray(80) + struct.pack("<I", len(faces))
    for f in faces:
        dados += struct.pack("<3f", 0, 0, 0)
        for i in f:
            dados += struct.pack("<3f", *v[i])
        dados += b"\0\0"
    Path(caminho).write_bytes(bytes(dados))


class TestPlano(unittest.TestCase):
    def test_plano_versionado_agrupa_uma_cor_por_placa_e_cabe_na_cama(self):
        plano = json.loads((RAIZ / "params" / "letreiro_familia_v2.placas.json").read_text(encoding="utf-8"))
        self.assertEqual(len(plano["placas"]), 6)
        self.assertEqual(plano["cama_mm"], 180)
        for placa in plano["placas"]:
            self.assertIn(placa["cor"], ("preto", "vermelho translucido"))
            partes = {i["parte"] for i in placa["pecas"]}
            self.assertEqual(partes <= {"coracao"}, placa["cor"] == "vermelho translucido", placa["nome"])


class TestPosicionar(unittest.TestCase):
    def peca(self, larg, alt):
        return {"caixa": [(0, larg), (0, alt), (0, 3)]}

    def test_centraliza_e_separa_pecas(self):
        r = p.posicionar([self.peca(150, 40), self.peca(80, 44)], 180)
        self.assertAlmostEqual(r[0][0], 15)
        self.assertAlmostEqual(r[1][0], 50)
        self.assertGreaterEqual(r[1][1] - (r[0][1] + 40), p.FOLGA_ENTRE_PECAS - 1e-9)

    def test_recusa_peca_maior_que_a_cama(self):
        with self.assertRaises(p.ErroPlacas):
            p.posicionar([self.peca(181, 10)], 180)
        with self.assertRaises(p.ErroPlacas):
            p.posicionar([self.peca(100, 100), self.peca(100, 80)], 180)


class TestArquivos(unittest.TestCase):
    def test_stl_valido_e_erros(self):
        with tempfile.TemporaryDirectory() as tmp:
            ok = Path(tmp) / "a.stl"
            escrever_stl(ok)
            v, t = p.ler_stl_binario(ok)
            self.assertEqual((len(v), len(t)), (4, 4))
            with self.assertRaises(p.ErroPlacas):
                p.ler_stl_binario(Path(tmp) / "nao_existe.stl")
            ruim = Path(tmp) / "b.stl"
            ruim.write_bytes(b"solid ascii\nendsolid")
            with self.assertRaises(p.ErroPlacas):
                p.ler_stl_binario(ruim)

    def test_gera_3mf_com_placas_e_objetos(self):
        with tempfile.TemporaryDirectory() as tmp:
            for nome in ("m_base", "m_escrita"):
                escrever_stl(Path(tmp) / f"{nome}.stl")
            plano = {"cama_mm": 180, "placas": [
                {"nome": "P1 Preto", "cor": "preto", "pecas": [{"modelo": "m", "parte": "base"}]},
                {"nome": "P2 Preto", "cor": "preto", "pecas": [{"modelo": "m", "parte": "escrita"}]}]}
            plano_arq = Path(tmp) / "plano.json"
            plano_arq.write_text(json.dumps(plano), encoding="utf-8")
            saida = Path(tmp) / "x.3mf"
            self.assertEqual(p.principal([str(plano_arq), "--saida", str(saida), "--stl", tmp]), 0)
            with zipfile.ZipFile(saida) as z:
                config = z.read("Metadata/model_settings.config").decode("utf-8")
                self.assertEqual(config.count("<plate>"), 2)
                self.assertIn("P2 Preto", config)
                self.assertIn('<item objectid="2"', z.read("3D/3dmodel.model").decode("utf-8"))

    def test_stl_por_placa_junta_as_pecas_da_placa_sem_sobrepor(self):
        with tempfile.TemporaryDirectory() as tmp:
            for nome in ("m_escrita", "m_tampa"):
                escrever_stl(Path(tmp) / f"{nome}.stl", largura=100, altura=20)
            plano = {"cama_mm": 180, "placas": [{"nome": "P2", "cor": "preto", "pecas": [
                {"modelo": "m", "parte": "escrita"}, {"modelo": "m", "parte": "tampa"}]}]}
            plano_arq = Path(tmp) / "plano.json"
            plano_arq.write_text(json.dumps(plano), encoding="utf-8")
            destino = Path(tmp) / "placas"
            self.assertEqual(p.principal([str(plano_arq), "--stl-por-placa", str(destino), "--stl", tmp]), 0)
            v, t = p.ler_stl_binario(destino / "P2.stl")
            self.assertEqual(len(t), 8)                       # 4 triângulos por peça
            (x0, x1), (y0, y1), _ = p.caixa(v)
            self.assertLessEqual(y1 - y0, 180)
            ys = sorted({round(y, 3) for _, y, _ in v})
            self.assertGreaterEqual(ys[-1] - ys[0], 45)       # duas peças de 20 mm com 5 mm entre elas

    def test_sem_saida_nenhuma_e_erro(self):
        with tempfile.TemporaryDirectory() as tmp:
            plano_arq = Path(tmp) / "plano.json"
            plano_arq.write_text(json.dumps({"cama_mm": 180, "placas": []}), encoding="utf-8")
            self.assertEqual(p.principal([str(plano_arq)]), 2)

    def test_erro_de_plano_devolve_codigo_2_sem_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(p.principal([str(Path(tmp) / "nao.json"), "--saida", str(Path(tmp) / "x.3mf")]), 2)


if __name__ == "__main__":
    unittest.main()
