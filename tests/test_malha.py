import math
import os
import struct
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import malha  # noqa: E402


def cubo(lado, origem=(0, 0, 0)):
    """12 triângulos de um cubo fechado, com orientação externa."""
    x, y, z = origem
    v = [(x + i * lado, y + j * lado, z + k * lado) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    def p(i, j, k):
        return v[i * 4 + j * 2 + k]
    faces = [
        (p(0, 0, 0), p(0, 1, 0), p(1, 1, 0)), (p(0, 0, 0), p(1, 1, 0), p(1, 0, 0)),   # z = 0
        (p(0, 0, 1), p(1, 1, 1), p(0, 1, 1)), (p(0, 0, 1), p(1, 0, 1), p(1, 1, 1)),   # z = lado
        (p(0, 0, 0), p(1, 0, 1), p(0, 0, 1)), (p(0, 0, 0), p(1, 0, 0), p(1, 0, 1)),   # y = 0
        (p(0, 1, 0), p(0, 1, 1), p(1, 1, 1)), (p(0, 1, 0), p(1, 1, 1), p(1, 1, 0)),   # y = lado
        (p(0, 0, 0), p(0, 0, 1), p(0, 1, 1)), (p(0, 0, 0), p(0, 1, 1), p(0, 1, 0)),   # x = 0
        (p(1, 0, 0), p(1, 1, 1), p(1, 0, 1)), (p(1, 0, 0), p(1, 1, 0), p(1, 1, 1)),   # x = lado
    ]
    return faces


def gravar_stl(caminho, triangulos, corte=0):
    with open(caminho, "wb") as f:
        f.write(b"\0" * 80)
        f.write(struct.pack("<I", len(triangulos)))
        for a, b, c in triangulos:
            f.write(struct.pack("<12fH", 0, 0, 0, *a, *b, *c, 0))
    if corte:
        with open(caminho, "r+b") as f:
            f.truncate(os.path.getsize(caminho) - corte)


class TestVolume(unittest.TestCase):
    def test_cubo_de_10_mm_tem_1000_mm3(self):
        self.assertAlmostEqual(malha.volume_de_triangulos(cubo(10)), 1000.0, places=3)

    def test_cubo_fora_da_origem_tem_o_mesmo_volume(self):
        self.assertAlmostEqual(malha.volume_de_triangulos(cubo(10, (100, -50, 7))), 1000.0, places=2)

    def test_borda_malha_vazia_tem_volume_zero(self):
        self.assertEqual(malha.volume_de_triangulos([]), 0.0)

    def test_volume_e_independente_da_orientacao_das_faces(self):
        invertido = [(a, c, b) for a, b, c in cubo(10)]
        self.assertAlmostEqual(malha.volume_de_triangulos(invertido), 1000.0, places=3)


def triangulo_inclinado(angulo_da_vertical, z=5.0, lado=10.0):
    """Triângulo voltado para baixo, com a normal inclinada `angulo_da_vertical` graus a partir da
    parede vertical (0 = vertical, 90 = horizontal virada para baixo), com centro na altura z."""
    a = math.radians(90 - angulo_da_vertical)   # inclinação do plano em relação à horizontal
    # base ao longo de X; o vetor em Y-Z desce com inclinação `a` em relação à horizontal
    p0 = (0.0, 0.0, z)
    p1 = (lado, 0.0, z)
    p2 = (0.0, lado * math.cos(a), z - lado * math.sin(a))
    # a ordem garante normal com componente z negativa para a > 0
    return [(p0, p2, p1)]


class TestBalanco(unittest.TestCase):
    def test_cubo_apoiado_na_mesa_nao_tem_balanco(self):
        self.assertEqual(malha.area_em_balanco(cubo(10), 45), 0.0)

    def test_cubo_suspenso_tem_a_face_inferior_como_balanco(self):
        self.assertAlmostEqual(malha.area_em_balanco(cubo(10, (0, 0, 5)), 45), 100.0, places=3)

    def test_borda_exatamente_45_graus_e_aceito(self):
        self.assertEqual(malha.area_em_balanco(triangulo_inclinado(45), 45), 0.0)

    def test_50_graus_da_vertical_e_reprovado(self):
        self.assertGreater(malha.area_em_balanco(triangulo_inclinado(50), 45), 0.0)

    def test_40_graus_da_vertical_e_aceito(self):
        self.assertEqual(malha.area_em_balanco(triangulo_inclinado(40), 45), 0.0)

    def test_face_horizontal_na_mesa_nao_conta(self):
        self.assertEqual(malha.area_em_balanco(triangulo_inclinado(90, z=0.0), 45), 0.0)

    def test_triangulo_degenerado_e_ignorado(self):
        ponto = (1.0, 1.0, 5.0)
        self.assertEqual(malha.area_em_balanco([(ponto, ponto, ponto)], 45), 0.0)

    def test_erro_angulo_fora_do_intervalo(self):
        for ruim in (0, -10, 90, 120):
            with self.assertRaises(malha.ErroMalha):
                malha.area_em_balanco(cubo(10), ruim)


class TestLeitura(unittest.TestCase):
    def test_le_stl_binario_e_calcula_volume(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "c.stl"
            gravar_stl(arquivo, cubo(20))
            self.assertAlmostEqual(malha.volume_do_stl(arquivo), 8000.0, places=2)

    def test_erro_arquivo_inexistente(self):
        with self.assertRaises(malha.ErroMalha):
            malha.volume_do_stl("C:/nao/existe.stl")

    def test_erro_arquivo_truncado(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "t.stl"
            gravar_stl(arquivo, cubo(10), corte=20)
            with self.assertRaisesRegex(malha.ErroMalha, "binário válido"):
                malha.volume_do_stl(arquivo)

    def test_erro_stl_ascii(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "a.stl"
            arquivo.write_text("solid x\nendsolid x\n" + " " * 100, encoding="ascii")
            with self.assertRaises(malha.ErroMalha):
                malha.volume_do_stl(arquivo)

    def test_erro_arquivo_curto_demais(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "c.stl"
            arquivo.write_bytes(b"abc")
            with self.assertRaisesRegex(malha.ErroMalha, "curto"):
                malha.volume_do_stl(arquivo)


if __name__ == "__main__":
    unittest.main()
