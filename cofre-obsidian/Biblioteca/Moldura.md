---
tags: [impressao-3d, biblioteca, modulo]
criado: 2026-09-24
status: testado-sem-impressao-real
tipo: biblioteca
data: 2026-09-24
resumo: Moldura com abertura, aba de apoio e rebaixo para o painel. Face frontal em z = 0 (sobre a mesa); o rebaixo abre para cima; chanfro de 45° na borda inferior. Sem suporte.
---
# Módulo moldura
Índice: [[Impressão 3D com IA - MOC]] · Registro: [[Registro - Fase 4 - Biblioteca de módulos]] · Código: lib/ no repositório (docs/biblioteca.md).

Moldura com abertura, aba de apoio e rebaixo para o painel. Face frontal em z = 0 (sobre a mesa); o rebaixo abre para cima; chanfro de 45° na borda inferior. Sem suporte.

| Parâmetro | Padrão |
|---|---|
| abertura | [60, 40] |
| apoio | 2 |
| borda | 4 |
| espessura | 5 |
| rebaixo | 2,5 |
| raio_canto | 3 |
| chanfro | 0,6 |

Tamanho externo = abertura + 2·apoio + 2·borda = 72 x 52 mm. Validações: apoio e borda ≥ parede mínima; parede frontal (espessura − rebaixo) ≥ 1,2 mm; chanfro < borda. Testes: volume analítico sem chanfro, chanfro reduz o volume sem mudar as medidas, bordas e erros.
## Pendente
Folgas e paredes são **provisórias** (roteiro do usuário): validar com peça impressa após a compra da impressora.
