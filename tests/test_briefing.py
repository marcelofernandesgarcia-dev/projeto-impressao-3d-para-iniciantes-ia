"""Testes do briefing de peça (skill ideia-para-peca-3d, modelos-de-documento/briefing.md; Guia Mestre, Fase 3).

O briefing traz números do projeto já preenchidos; estes testes garantem que eles continuam iguais à configuração e à lib.
"""

import json
import os
import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRIEFING = RAIZ / ".claude" / "skills" / "ideia-para-peca-3d" / "modelos-de-documento" / "briefing.md"
CFG = json.loads((RAIZ / "config" / "projeto.json").read_text(encoding="utf-8"))


def virgula(v):
    """1.2 -> '1,2'; 45 -> '45'; 0.15 -> '0,15'."""
    return f"{v:g}".replace(".", ",")


class TestBriefing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texto = BRIEFING.read_text(encoding="utf-8")

    def test_tem_os_cinco_elementos_e_as_etapas_de_controle(self):
        for titulo in ("## 1. Papel", "## 2. Contexto", "## 3. Dimensões e componentes", "## 4. Saída desejada",
                       "## 5. Restrições de fabricação", "## 6. Suposições do assistente", "## 7. Dúvidas", "## 8. Portões"):
            self.assertIn(titulo, self.texto)
        self.assertIn("Aguardando a sua confirmação antes de criar qualquer arquivo", self.texto)

    def test_numeros_do_projeto_coincidem_com_a_configuracao(self):
        r = CFG["regras"]
        self.assertIn(f"| Parede mínima | {virgula(r['parede_minima_mm'])} mm", self.texto)
        self.assertIn(f"| Saliência sem suporte | até {virgula(r['angulo_balanco_max_graus'])}°", self.texto)
        self.assertIn(f"| Cabe na cama | {virgula(max(CFG['impressora']['volume_mm']))} mm", self.texto)
        self.assertIn(f"tombamento mínimo {virgula(r['angulo_tombamento_min_graus'])}°", self.texto)
        f = r["folgas_encaixe_mm"]
        duas = lambda v: f"{v:.2f}".replace(".", ",")          # a tabela do briefing usa duas casas decimais
        self.assertIn(f"press {duas(f['press'])}; close {duas(f['close'])}; slide {duas(f['slide'])}; loose {duas(f['loose'])} mm", self.texto)
        volume = CFG["impressora"]["volume_mm"]
        self.assertIn(f"cama {volume[0]} x {volume[1]} x {volume[2]} mm", self.texto)

    def test_arquivos_citados_existem(self):
        citados = set(re.findall(r"`((?:lib|scripts|config|params|modelos)/[\w./<>-]+)`", self.texto))
        citados |= {"lib/padroes.scad", "lib/furos.scad", "config/projeto.json", "scripts/ciclo.py", "scripts/vistas.py"}
        for caminho in sorted(citados):
            if "<" in caminho or "*" in caminho:              # exemplos com marcador (<nome>) não são arquivos reais
                continue
            self.assertTrue((RAIZ / caminho).exists(), caminho)
        for nome in ("criterios-de-design.md", "cores-e-acabamentos.md"):
            self.assertTrue((BRIEFING.parent.parent / "referencias" / nome).exists(), nome)

    def test_nao_tem_dado_pessoal_nem_nome_de_familia(self):
        for nome in ("MARCELO", "AUDREY", "GABRIEL", "ISABELA"):
            self.assertNotIn(nome, self.texto.upper())

    def test_skill_aponta_para_o_briefing_na_etapa_de_entender(self):
        skill = (BRIEFING.parent.parent / "SKILL.md").read_text(encoding="utf-8")
        entender = skill[skill.index("### 1. Entender"):skill.index("### 2. Classificar")]
        self.assertIn("modelos-de-documento/briefing.md", entender)
        self.assertIn("briefing.md", skill[skill.index("## Arquivos desta skill"):])


if __name__ == "__main__":
    unittest.main()
