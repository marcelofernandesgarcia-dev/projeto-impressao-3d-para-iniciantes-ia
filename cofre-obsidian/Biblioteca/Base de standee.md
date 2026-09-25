---
tags: [impressao-3d, biblioteca, modulo]
criado: 2026-09-24
status: testado-sem-impressao-real
tipo: biblioteca
data: 2026-09-24
resumo: Bloco com ranhura para chapa em pé. A ranhura abre para cima, com paredes nas pontas.
---
# Módulo base_standee
Índice: [[Impressão 3D com IA - MOC]] · Registro: [[Registro - Fase 4 - Biblioteca de módulos]] · Código: lib/ no repositório (docs/biblioteca.md).

Bloco com ranhura para chapa em pé. A ranhura abre para cima, com paredes nas pontas.

| Parâmetro | Padrão |
|---|---|
| espessura_chapa | 3 |
| largura_chapa | 60 |
| largura_base | 70 |
| profundidade_base | 20 |
| altura_base | 10 |
| ranhura (profundidade) | 6 |
| folga | 0,3 |
| chanfro | 1 |

Validações: paredes mínimas nas pontas e ao redor da ranhura; fundo sob a ranhura ≥ 1,2 mm. Testes: volume analítico (0,05%), borda 62,71 aceita e 62,69 reprovada (mínimo 62,7 mm).
Estabilidade em uso real **não validada**.
## Pendente
Folgas e paredes são **provisórias** (roteiro do usuário): validar com peça impressa após a compra da impressora.
