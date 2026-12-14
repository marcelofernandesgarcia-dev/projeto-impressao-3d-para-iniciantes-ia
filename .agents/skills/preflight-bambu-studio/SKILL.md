---
name: preflight-bambu-studio
description: Gera o Cartão de Pré-voo para Bambu Lab A1 mini (scripts/preflight.py), calcula camadas exatas de pausa para troca de cor e orienta o fatiamento no Bambu Studio. Não use para modelagem OpenSCAD, edição de parâmetros .scad ou calibração de folgas.
---

# Pré-voo Bambu Studio (A1 mini)

1. Use `scripts/preflight.py` (`gerar_cartao_preflight`) após aprovação no `ciclo.py`.
2. Selecione o perfil de objetivo (`rapida`, `equilibrada`, `resistente`, `fino`) para definir altura de camada, paredes e preenchimento.
3. Para troca de cor por altura, calcule a camada de pausa com `calcular_camada_pausa(altura_troca_mm, altura_camada_mm)`.
4. Oriente o usuário a usar `Textured PEI Plate`, conferir orientação na mesa, suportes e inserir *Add Pause* na camada calculada na aba *Preview* do Bambu Studio.
5. Nunca modifique ou saia da conta logada no Bambu Studio.
