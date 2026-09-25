---
tags: [impressao-3d, regra, validacao]
data: 2026-09-24
tipo: regra
status: ativo
resumo: Regra do usuário de 24/09/2026: depois de analisar um produto, perguntar se a peça deve ser apresentada no OpenSCAD e no Bambu Studio para ele validar; só com sim explícito.
---

> **Atualização de 25/09/2026 (usuário):** "Utilize sempre os sistemas, quero acompanhar a criação e alterações." A partir daqui o assistente **abre ou atualiza o modelo no OpenSCAD e importa no Bambu Studio a cada criação ou alteração, sem perguntar antes**. O texto abaixo é o histórico da regra de 24/09/2026 e não vale mais no ponto de perguntar.

# Regra: validar antes de apresentar nos programas

Definida pelo usuário em 24/09/2026, logo após a [[Suporte de celular para moto v2]]. Segue a [[Regra do projeto - Uso pessoal]].

**Depois da análise de um produto** (ciclo, requisitos e verificação espacial, ver [[Skill uso-e-viabilidade-3d]]), o assistente **pergunta se a peça deve ser apresentada nos sistemas (OpenSCAD e Bambu Studio) para o usuário validar**. Só abre, importa ou fatia depois de um "sim" explícito. Um pedido explícito de abrir nos programas, na própria mensagem do usuário, já vale como "sim".

A pergunta resume o resultado: o que passou, o que reprovou, o que está pendente e a maturidade (M0 a M5). A resposta (sim, não, ajustar antes) é registrada na nota do modelo. A validação é do usuário: a análise não a substitui e não sobe a maturidade além do provado.

Onde está escrita: `CLAUDE.md`, skill `acompanhamento-visual` (regra e passo 0 do ritual) e skill `uso-e-viabilidade-3d` (portão G6b). Ver [[Impressão 3D com IA - MOC]].
