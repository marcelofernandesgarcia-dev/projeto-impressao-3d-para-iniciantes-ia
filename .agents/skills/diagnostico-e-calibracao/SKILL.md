---
name: diagnostico-e-calibracao
description: Orienta o diagnóstico de defeitos físicos de impressão (stringing, warping, encaixe, falhas de topo) usando ebook/erros.json e calibra folgas em config/projeto.json via scripts/diagnostico.py. Não use para criar novos arquivos .scad ou fatiar modelos .3mf.
---

# Diagnóstico e Calibração de Folgas

1. Para defeitos físicos relatados pelo usuário, consulte `SINTOMAS_FISICOS` e `ebook/erros.json` por meio de `scripts/diagnostico.py`.
2. Para atualizar folgas após imprimir `calibracao_folga.scad`, utilize `diagnostico.atualizar_folgas_projeto`, que valida a ordem estrita `press < close < slide < loose` via `regras.validar_folgas_encaixe`.
3. Nunca edite `config/projeto.json` manualmente com valores fora de ordem ou negativos.
4. Após atualizar `config/projeto.json`, execute `python -m unittest discover -s tests`.
