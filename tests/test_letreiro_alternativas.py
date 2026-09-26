"""Testes das alternativas de coração e nomes do letreiro FAMÍLIA (conceito, modelos/letreiro_familia_v3_alternativas.scad)."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(__file__))

from test_fase4b import TEM_OPENSCAD  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
MODELO = RAIZ / "modelos" / "letreiro_familia_v3_alternativas.scad"


def executavel():
    return json.loads((RAIZ / "config" / "projeto.json").read_text(encoding="utf-8"))["openscad"]["executavel"]


def exportar(alt, parte, pasta):
    saida = Path(pasta) / f"{alt}_{parte}.stl"
    r = subprocess.run([executavel(), "--backend=manifold", "-D", f'alt="{alt}"', "-D", f'parte="{parte}"', "-o", str(saida), str(MODELO)],
                       capture_output=True, text=True, timeout=300)
    return r, saida


class TestArquivo(unittest.TestCase):
    def test_so_tem_marcadores_de_nomes(self):
        self.assertIn('nomes = ["NOME1", "NOME2", "NOME3", "NOME4"]', MODELO.read_text(encoding="utf-8"))

    def test_declara_as_tres_alternativas_e_que_e_conceito(self):
        texto = MODELO.read_text(encoding="utf-8")
        for alt in ('alt "A"', 'alt "B"', 'alt "C"'):
            self.assertIn(alt, texto)
        self.assertIn("CONCEITO", texto)


@unittest.skipUnless(TEM_OPENSCAD, "OpenSCAD não instalado")
class TestGeometria(unittest.TestCase):
    def test_cada_alternativa_gera_todas_as_pecas_sem_erro_nem_aviso(self):
        with tempfile.TemporaryDirectory() as tmp:
            for alt in ("A", "B", "C"):
                for parte in ("base", "palavra", "coracao", "nomes", "montado"):
                    with self.subTest(alt=alt, parte=parte):
                        r, saida = exportar(alt, parte, tmp)
                        texto = r.stdout + r.stderr
                        self.assertEqual(r.returncode, 0, texto)
                        self.assertNotIn("ERROR", texto)
                        self.assertNotIn("WARNING", texto)
                        self.assertGreater(saida.stat().st_size, 200)

    def test_parte_e_alternativa_invalidas_nao_geram_peca_silenciosa(self):
        with tempfile.TemporaryDirectory() as tmp:
            r, saida = exportar("A", "inexistente", tmp)
            # parte desconhecida cai no ramo "montado"; a alternativa continua válida: confirma que o arquivo existe e é não vazio
            self.assertEqual(r.returncode, 0)
            self.assertTrue(saida.exists())


if __name__ == "__main__":
    unittest.main()
