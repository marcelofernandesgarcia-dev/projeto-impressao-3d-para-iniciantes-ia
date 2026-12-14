---
name: ciclo-validacao-3d
description: Executa o ciclo de modelagem (scripts/ciclo.py) com OpenSCAD --backend=manifold, gera STL/PNG e traduz reprovações com scripts/tradutor_erros.py. Não use para edição livre de texto do ebook, gestão do cofre Obsidian ou fatiamento direto no Bambu Studio.
---

# Ciclo de Validação 3D

1. Execute `python scripts/ciclo.py <modelo> --conjunto <conjunto>` na raiz do repositório.
2. Interprete o código de saída: `0` aprovado, `1` reprovado nas regras, `2` uso/configuração inválida, `3` falha do OpenSCAD.
3. Em caso de reprovação (`1`), passe as mensagens de `stl/manifesto.json` por `scripts/tradutor_erros.py` para gerar explicação em 3 partes (*o que aconteceu*, *como resolver*, *autocorreção*).
4. Nunca altere limites de `config/projeto.json` para forçar aprovação sem validação física.
