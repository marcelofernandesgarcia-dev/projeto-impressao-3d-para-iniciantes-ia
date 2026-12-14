---
name: criar-template-parametrico
description: Cria ou altera modelos .scad parametrizados em modelos/ e conjuntos em params/ para uso no OpenSCAD Manifold e na interface web. Não use para fatiamento no Bambu Studio, diagnóstico de defeitos físicos ou alterações de infraestrutura/MCP.
---

# Criar Template Paramétrico

1. Declare todas as dimensões e folgas como variáveis parametrizadas e comentadas no topo do arquivo `.scad` em `modelos/`.
2. Reutilize padrões de `lib/` (como folgas `press`, `close`, `slide`, `loose`) em vez de duplicar geometria.
3. Respeite os limites de `config/projeto.json` (`180×180×180 mm`, parede mínima `1.2 mm`, camada de cor mínima `0.8 mm`).
4. Crie ou atualize `params/<modelo>.json` (conjuntos padrão), `params/<modelo>.meta.json` e `params/<modelo>.esperado.json`. Dados pessoais ficam exclusivamente em `params/<modelo>.local.json` (não versionado).
5. Valide com `python scripts/ciclo.py <modelo> --conjunto <conjunto>` e `python -m unittest discover -s tests`.
