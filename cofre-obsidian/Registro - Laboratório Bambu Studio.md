---
tags: [impressao-3d, registro, bambu-studio]
data: 2026-09-24
tipo: registro
status: ativo
resumo: Laboratório do Bambu Studio 02.08.04.57: seis exercícios com medidas; detalhes em docs/laboratorio-bambu.md.
---
# Registro: laboratório do Bambu Studio

Seis exercícios na versão 02.08.04.57, com medidas. Detalhes e tabelas: `docs/laboratorio-bambu.md` no repositório `impressao-3d`.

- **Malha booleana:** o menu aplica só união (19.136,5 mm³ = esperado). Diferença e interseção não apareceram. Para recortar o bolso, o OpenSCAD continua sendo o caminho.
- **Parte negativa:** corta no fatiamento, não altera a malha exportada.
- **Adicionar SVG:** extrusão padrão 10 mm; volume conferido contra a área do polígono (4.358,3 mm³). Serve de base para o Bloco 3.
- **Texto:** fontes do sistema; conferir licença antes de vender.
- **Alinhar/Distribuir:** X, Y e Z; conferido só visualmente.
- **Compensação XY (medida no G-code):** furo +0,2 aumenta o raio em 0,2 mm; contorno +0,3 aumenta o bloco em 0,3 mm por lado; por objeto exige Avançado + modo Objetos.

Regra mantida: folga no modelo ou no fatiador, nunca nos dois (ver [[Calibração de folga]]). Aplica-se ao [[Letreiro PAPAI v2]].

Próximo: Fase 4c (SVG por cor, 3MF colorido) e Fase 5 (calculadora). Ver [[Plano de Ação - Impressão 3D]] e [[Impressão 3D com IA - MOC]].
