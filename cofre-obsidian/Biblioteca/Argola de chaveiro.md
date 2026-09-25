---
tags: [impressao-3d, biblioteca, modulo]
criado: 2026-09-24
status: testado-sem-impressao-real
tipo: biblioteca
data: 2026-09-24
resumo: Argola plana para chaveiro, centrada em (0, 0). Imprime deitada, sem suporte.
---
# Módulo argola_chaveiro
Índice: [[Impressão 3D com IA - MOC]] · Registro: [[Registro - Fase 4 - Biblioteca de módulos]] · Código: lib/ no repositório (docs/biblioteca.md).

Argola plana para chaveiro, centrada em (0, 0). Imprime deitada, sem suporte.

| Parâmetro | Padrão |
|---|---|
| diam_externo | 12 |
| diam_furo | 5 |
| espessura | 3 |

Validações: parede = (externo − furo)/2 ≥ parede mínima (1,2 mm); espessura ≥ 1,2 mm; externo > furo. Testes: medidas e volume analítico (0,5%), parede exatamente 1,2 mm aceita, 1,15 mm reprovada.
## Pendente
Folgas e paredes são **provisórias** (roteiro do usuário): validar com peça impressa após a compra da impressora.
