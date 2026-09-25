---
tags: [impressao-3d, biblioteca, modulo]
criado: 2026-09-24
status: testado-sem-impressao-real
tipo: biblioteca
data: 2026-09-24
resumo: Texto em relevo com base em z = 0; o chamador o posiciona sobre a peça.
---
# Módulo texto_relevo
Índice: [[Impressão 3D com IA - MOC]] · Registro: [[Registro - Fase 4 - Biblioteca de módulos]] · Código: lib/ no repositório (docs/biblioteca.md).

Texto em relevo com base em z = 0; o chamador o posiciona sobre a peça.

| Parâmetro | Padrão |
|---|---|
| texto | "TESTE" |
| tamanho | 18 |
| altura | 1 |
| fonte | Liberation Sans Bold (`fonte_padrao`) |

Validações: texto não vazio, tamanho e altura positivos. Testes: altura do relevo define a altura da peça; três casos de erro.
## Pendente
Folgas e paredes são **provisórias** (roteiro do usuário): validar com peça impressa após a compra da impressora.
