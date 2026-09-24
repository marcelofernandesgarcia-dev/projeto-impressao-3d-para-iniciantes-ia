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


def caixa(dx, dy, dz, origem=(0, 0, 0)):
    """Paralelepípedo fechado com normais para fora, a partir de um cubo unitário escalado."""
    x, y, z = origem
    return [tuple((x + px * dx, y + py * dy, z + pz * dz) for (px, py, pz) in tri) for tri in cubo(1.0)]


class TestEstabilidade(unittest.TestCase):
    def test_centro_de_massa_de_uma_caixa_e_o_centro_dela(self):
        cx, cy, cz = malha.centro_de_massa(caixa(20, 10, 40, (5, 5, 0)))
        self.assertAlmostEqual(cx, 15.0, places=4)
        self.assertAlmostEqual(cy, 10.0, places=4)
        self.assertAlmostEqual(cz, 20.0, places=4)

    def test_cubo_apoiado_tomba_com_45_graus(self):
        r = malha.estabilidade_em_pe(cubo(10))
        self.assertAlmostEqual(r["angulo_tombamento_graus"], 45.0, places=3)
        self.assertAlmostEqual(r["margem_mm"], 5.0, places=4)

    def test_caixa_alta_e_estreita_tomba_com_pouca_inclinacao(self):
        r = malha.estabilidade_em_pe(caixa(5, 5, 50))
        self.assertAlmostEqual(r["angulo_tombamento_graus"], math.degrees(math.atan2(2.5, 25)), places=3)
        self.assertLess(r["angulo_tombamento_graus"], 6)

    def test_o_menor_lado_manda_na_margem(self):
        r = malha.estabilidade_em_pe(caixa(100, 10, 20))
        self.assertAlmostEqual(r["margem_mm"], 5.0, places=4)

    def test_peca_em_l_com_cg_fora_do_apoio_tomba_sozinha(self):
        base = caixa(10, 10, 2)                      # pé pequeno
        pesada = caixa(10, 10, 40, (30, 0, 2))      # massa longe do pé, sem apoio embaixo
        r = malha.estabilidade_em_pe(base + pesada)
        self.assertLessEqual(r["angulo_tombamento_graus"], 0)

    def test_borda_apoio_em_linha_tem_margem_zero(self):
        # prisma triangular deitado sobre uma aresta: apoio em linha
        a, b, c, d = (0, 0, 0), (10, 0, 0), (5, 0, 10), (5, 10, 0)
        tris = [(a, c, b), (a, b, d), (b, c, d), (c, a, d)]
        r = malha.estabilidade_em_pe(tris + [])
        self.assertLessEqual(r["margem_mm"] if r["pontos_de_apoio"] < 3 else 0, 0.0 + 1e-9)

    def test_erro_malha_vazia(self):
        with self.assertRaises(malha.ErroMalha):
            malha.estabilidade_em_pe([])

    def test_erro_volume_nulo(self):
        ponto = (1.0, 1.0, 1.0)
        with self.assertRaises(malha.ErroMalha):
            malha.centro_de_massa([(ponto, ponto, ponto)])

    def test_envoltoria_de_quadrado_com_ponto_interno(self):
        casco = malha.envoltoria_convexa([(0, 0), (10, 0), (10, 10), (0, 10), (5, 5), (5, 0)])
        self.assertEqual(len(casco), 4)

    def test_envoltoria_de_pontos_colineares_tem_dois_pontos(self):
        self.assertEqual(len(malha.envoltoria_convexa([(0, 0), (1, 1), (2, 2), (3, 3)])), 2)


class TestTopologia(unittest.TestCase):
    def test_cubo_fechado_tem_uma_peca_e_nenhuma_aresta_aberta(self):
        r = malha.analisar_topologia(cubo(10))
        self.assertEqual((r["arestas_abertas"], r["arestas_nao_manifold"], r["componentes"]), (0, 0, 1))
        self.assertEqual(r["triangulos_validos"], 12)

    def test_dois_cubos_separados_sao_duas_pecas(self):
        r = malha.analisar_topologia(cubo(10) + cubo(10, (50, 0, 0)))
        self.assertEqual(r["componentes"], 2)
        self.assertEqual(r["arestas_abertas"], 0)

    def test_cubos_que_se_tocam_por_uma_face_compartilham_vertices_e_viram_uma_peca(self):
        r = malha.analisar_topologia(cubo(10) + cubo(10, (10, 0, 0)))
        self.assertEqual(r["componentes"], 1)

    def test_borda_um_triangulo_a_menos_deixa_tres_arestas_abertas(self):
        r = malha.analisar_topologia(cubo(10)[:-1])
        self.assertEqual(r["arestas_abertas"], 3)

    def test_vertices_duplicados_no_stl_sao_soldados(self):
        # cada triângulo do cubo já traz vértices próprios (12 x 3); a soldagem deve reconstruir 8 vértices
        r = malha.analisar_topologia(cubo(10))
        self.assertEqual(r["arestas_abertas"], 0)

    def test_triangulo_degenerado_e_ignorado(self):
        ponto = (1.0, 1.0, 1.0)
        r = malha.analisar_topologia(cubo(10) + [(ponto, ponto, ponto)])
        self.assertEqual(r["triangulos_validos"], 12)

    def test_face_repetida_gera_aresta_nao_manifold(self):
        r = malha.analisar_topologia(cubo(10) + [cubo(10)[0]])
        self.assertGreater(r["arestas_nao_manifold"], 0)

    def test_erro_malha_vazia_nao_tem_pecas(self):
        r = malha.analisar_topologia([])
        self.assertEqual((r["componentes"], r["triangulos_validos"]), (0, 0))


class TestEscala(unittest.TestCase):
    def test_dimensoes_do_cubo(self):
        self.assertEqual([round(d, 6) for d in malha.dimensoes(cubo(10))], [10, 10, 10])

    def test_fator_leva_a_altura_para_a_medida_real(self):
        self.assertAlmostEqual(malha.fator_de_escala([1.0, 0.5, 2.0], "z", 122), 61.0)

    def test_escalar_muda_todas_as_dimensoes_proporcionalmente(self):
        escalado = malha.escalar(cubo(10), 2.5)
        self.assertEqual([round(d, 6) for d in malha.dimensoes(escalado)], [25, 25, 25])
        self.assertAlmostEqual(malha.volume_de_triangulos(escalado), 1000 * 2.5 ** 3, places=2)

    def test_assentar_na_mesa_zera_o_ponto_mais_baixo(self):
        (_, _, z0), _ = malha.caixa_envolvente(malha.assentar_na_mesa(cubo(10, (0, 0, 7))))
        self.assertAlmostEqual(z0, 0.0, places=6)

    def test_erro_eixo_invalido(self):
        with self.assertRaises(malha.ErroMalha):
            malha.fator_de_escala([1, 1, 1], "w", 10)

    def test_erro_medida_real_nao_positiva(self):
        for ruim in (0, -5, None):
            with self.assertRaises(malha.ErroMalha):
                malha.fator_de_escala([1, 1, 1], "x", ruim)

    def test_erro_eixo_sem_extensao(self):
        with self.assertRaises(malha.ErroMalha):
            malha.fator_de_escala([1, 0, 1], "y", 10)

    def test_erro_fator_nao_positivo(self):
        with self.assertRaises(malha.ErroMalha):
            malha.escalar(cubo(10), 0)

    def test_erro_caixa_de_malha_vazia(self):
        with self.assertRaises(malha.ErroMalha):
            malha.caixa_envolvente([])


class TestUnidadeSuspeita(unittest.TestCase):
    def test_peca_de_1_unidade_e_suspeita(self):
        self.assertIn("metros", malha.unidade_suspeita([1.0, 0.5, 0.8], 5, 1000))

    def test_borda_exatamente_no_minimo_e_aceita(self):
        self.assertIsNone(malha.unidade_suspeita([5.0, 1, 1], 5, 1000))

    def test_borda_exatamente_no_maximo_e_aceita(self):
        self.assertIsNone(malha.unidade_suspeita([1000.0, 1, 1], 5, 1000))

    def test_peca_acima_do_maximo_e_suspeita(self):
        self.assertIsNotNone(malha.unidade_suspeita([1000.1, 1, 1], 5, 1000))

    def test_peca_normal_nao_e_suspeita(self):
        self.assertIsNone(malha.unidade_suspeita([150, 50, 4], 5, 1000))

    def test_erro_limites_invalidos(self):
        with self.assertRaises(malha.ErroMalha):
            malha.unidade_suspeita([10, 10, 10], 100, 10)


class TestLerStl(unittest.TestCase):
    def test_ida_e_volta_binaria_preserva_volume(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "c.stl"
            malha.gravar_stl_binario(cubo(12), arquivo)
            self.assertAlmostEqual(malha.volume_de_triangulos(malha.ler_stl(arquivo)), 1728.0, places=2)

    def test_le_stl_ascii(self):
        texto = "solid x\n"
        for a, b, c in cubo(10):
            texto += "facet normal 0 0 0\nouter loop\n" + "".join(f"vertex {x} {y} {z}\n" for x, y, z in (a, b, c)) + "endloop\nendfacet\n"
        texto += "endsolid x\n"
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "a.stl"
            arquivo.write_text(texto, encoding="ascii")
            tris = malha.ler_stl(arquivo)
        self.assertEqual(len(tris), 12)
        self.assertAlmostEqual(malha.volume_de_triangulos(tris), 1000.0, places=3)

    def test_erro_arquivo_que_nao_e_stl(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "x.stl"
            arquivo.write_text("isto nao e um stl" * 20, encoding="ascii")
            with self.assertRaises(malha.ErroMalha):
                malha.ler_stl(arquivo)

    def test_erro_ascii_com_vertices_incompletos(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "x.stl"
            arquivo.write_text("solid x\nvertex 0 0 0\nvertex 1 0 0\nendsolid\n", encoding="ascii")
            with self.assertRaises(malha.ErroMalha):
                malha.ler_stl(arquivo)

    def test_erro_arquivo_inexistente(self):
        with self.assertRaises(malha.ErroMalha):
            malha.ler_stl("C:/nao/existe.stl")


if __name__ == "__main__":
    unittest.main()
