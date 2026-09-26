---
tags: [impressao-3d, biblioteca, modulo]
criado: 2026-09-24
status: testado-sem-impressao-real
tipo: biblioteca
data: 2026-09-24
resumo: Encaixe para unir peças. Eixo em +z, base em z = 0. Imprime sem suporte com o eixo na vertical.
---
# Módulos pino e soquete
Índice: [[Impressão 3D com IA - MOC]] · Registro: [[Registro - Fase 4 - Biblioteca de módulos]] · Código: lib/ no repositório (docs/biblioteca.md).

Encaixe para unir peças. Eixo em +z, base em z = 0. Imprime sem suporte com o eixo na vertical.

| Módulo | Parâmetros (padrão) |
|---|---|
| `pino` | diam 5, altura 2,5, chanfro 0,6 |
| `soquete` | diam 5, profundidade 2,8, folga 0,25 (padrão desde 26/09/2026; antes 0,3), chanfro 0,6, extra 0,01 |

A folga é **diametral**: soquete = pino + folga. O chanfro de entrada do soquete é de 0,6 mm por lado (raio de 2,65 para 3,25 mm). Validações: pino ≥ 2,4 mm de diâmetro; chanfro menor que metade do diâmetro; folga não negativa.
Testes: volume analítico com o fator de aproximação poligonal, diferença de diâmetro soquete − pino igual à folga (0,3 mm), bordas e erros.
## Pendente
Folgas e paredes são **provisórias** (roteiro do usuário): validar com peça impressa após a compra da impressora.
