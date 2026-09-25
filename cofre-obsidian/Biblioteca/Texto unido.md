---
tags: [impressao-3d, biblioteca, modulo]
criado: 2026-09-24
status: testado-sem-impressao-real
tipo: biblioteca
data: 2026-09-24
resumo: Texto em relevo com as letras fundidas em uma peça só (técnica de letreiro multipartes dos vídeos de referência, feita por código).
---
# Módulo texto_unido
Índice: [[Impressão 3D com IA - MOC]] · Registro: [[Registro - Fase 4b - Calibração e análise de STL]] · Relacionado: [[Texto em relevo]]

Texto em relevo com as letras **fundidas em uma peça só** (técnica de letreiro multipartes dos vídeos de referência, feita por código).

| Parâmetro | Padrão |
|---|---|
| texto | "ORE" |
| tamanho | 10 |
| altura | 2 |
| espacamento | 0,8 (aceito de 0,3 a 1,5) |

Medido (Liberation Sans Bold, tamanho 10): "ORE" e "TESTE" viram uma peça com espaçamento <= 0,85; "amor" com <= 0,8; com 0,9 ou mais continuam soltas (3, 5 e 4 peças). O valor depende de fonte e texto, por isso o ciclo confere `componentes: 1` no `.esperado.json` e reprova se as letras não se fundiram. Modelo de exemplo: `letreiro_exemplo`.