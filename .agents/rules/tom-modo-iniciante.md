---
description: Regra de comunicação e tradução de erros técnicos no Modo Iniciante do aplicativo impressao-3d-ia.
---

# Tom e Tradução no Modo Iniciante

Sempre que `scripts/ciclo.py` ou a validação preventiva reprovar uma peça, a mensagem exibida ao usuário no Modo Iniciante **não** deve parar no código/termo técnico. Deve ser traduzida em **3 partes fixas** (implementadas em `scripts/tradutor_erros.py`):

1. **O que aconteceu na impressora:** explicação física simples do problema na Bambu Lab A1 mini (ex.: bico `0.4 mm`, mesa `180×180×180 mm`, queda de filamento acima de `45°`).
2. **Como resolver:** orientação direta e acionável em linguagem cotidiana.
3. **Ação rápida / Parâmetro:** qual campo ajustar e, quando aplicável, botão de autocorreção para o valor mínimo seguro lido de `config/projeto.json`.
