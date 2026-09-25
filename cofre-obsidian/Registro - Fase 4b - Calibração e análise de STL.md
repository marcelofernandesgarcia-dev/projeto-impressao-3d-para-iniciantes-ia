---
tags: [impressao-3d, registro]
criado: 2026-09-24
status: concluida
tipo: registro
data: 2026-09-24
resumo: Fase 4b: calibração de folga e análise de STL externo; a folga fica no modelo ou na compensação do fatiador, documentada.
---
# Registro - Fase 4b
Voltar ao [[Impressão 3D com IA - MOC]] · [[Plano de Ação - Impressão 3D]] · anterior: [[Registro - Fase 4 - Biblioteca de módulos]] · origem: [[Vídeos de referência - 24-09-2026]]

## Entregue (repositório `C:\Users\marce\Projetos\impressao-3d`)
1. **Regra folga no modelo OU compensação do fatiador** documentada em `CLAUDE.md`, `docs/biblioteca.md` e `docs/calibracao-folga.md`.
2. **Peça de calibração:** [[Calibração de folga]] (preparada, não executada).
3. **`scripts/analisar_stl.py`:** analisa STL de IA ou de terceiros (binário e ASCII): malha fechada, peças separadas, medidas, volume, balanço, unidade suspeita; reescala por medida real (`--medida z=122`) e assenta na mesa. Base em `scripts/malha.py`.
4. **Módulo [[Texto unido]]** e modelo `letreiro_exemplo`.
5. **Ciclo:** passa a exigir malha fechada em toda peça imprimível e a conferir `componentes` quando declarado.
- Testes: **188**, todos passando (eram 111); `py_compile` sem erro. Linter e tipos: sem ferramenta instalada.

## Descobertas
| Achado | Detalhe |
|---|---|
| Texto solto | "TESTE" sozinho são 5 peças (uma por letra); o analisador mostrou o problema que a técnica dos vídeos resolve. |
| Espaçamento que funde | 0,8 ou menos funde "ORE", "TESTE" e "amor"; 0,9 ou mais não. |
| Erro de fórmula no meu teste | A calibração inicial tinha o chanfro do furo na face da mesa e o corte rente à face de cima; corrigido (chanfro em cima, corte atravessando). |
| Erro de chamada nos testes | Aspas escapadas à mão no `-D` quebravam o valor; o subprocess do Python já escapa. |
| Ordem de `assert` no OpenSCAD | `max()` de lista vazia avisava antes do `assert` claro; guardado. |
| Fatiamento | As duas placas de calibração: 12,37 g e 29 min 14 s (A1 mini, PLA Basic, 0,20 mm). |

## Não validado
Folgas e paredes (provisórias, sem impressora), 3MF como entrada do analisador, estabilidade real das peças.

## Próximo
Estudo prático no Bambu Studio (Mesh Boolean, parte negativa, Add SVG, compensação por objeto), depois Fase 4c: `arte_extrudada` e exportação de 3MF colorido.