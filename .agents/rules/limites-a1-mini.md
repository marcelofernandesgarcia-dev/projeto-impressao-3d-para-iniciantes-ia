---
description: Limites físicos da Bambu Lab A1 mini e regras de criticidade (C0-C3) e maturidade (M0-M5) do projeto impressao-3d-ia.
---

# Limites Físicos — Bambu Lab A1 mini

Todos os valores oficiais residem em `config/projeto.json` (nunca duplicar números fixos em código puro):
- **Volume útil máximo:** `180 × 180 × 180 mm`.
- **Parede mínima estrutural:** `1.2 mm` (referência de bico padrão `0.4 mm`).
- **Ângulo máximo de balanço sem suporte:** `45°` (área tolerada `1.0 mm²`).
- **Espessura mínima de camada de cor/relevo:** `0.8 mm`.
- **Folgas diametrais de encaixe (`press < close < slide < loose`):** lidas dinamicamente de `regras.folgas_encaixe_mm` em `config/projeto.json`.

## Criticidade (`C0`–`C3`) e Maturidade (`M0`–`M5`)
- **C0 / C1:** peças decorativas ou utilitárias leves — exigem maturidade mínima **`M4`** para status de produto.
- **C2 / C3:** peças funcionais submetidas a carga, vibração ou calor — exigem maturidade mínima **`M5`** para status de produto.
- Sem impressão física validada, nenhum modelo ultrapassa `M2`.
