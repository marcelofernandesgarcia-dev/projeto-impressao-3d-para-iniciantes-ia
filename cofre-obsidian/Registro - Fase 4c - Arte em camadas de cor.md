---
tags: [impressao-3d, registro, svg, cores]
data: 2026-09-24
tipo: registro
status: ativo
resumo: Fase 4c: arte em camadas de cor (módulo arte_extrudada e modelo arte_exemplo); detalhes em docs/arte-extrudada.md.
---
# Registro: Fase 4c, arte em camadas de cor

Detalhes: `docs/arte-extrudada.md` no repositório. Módulo novo `arte_extrudada` e modelo `arte_exemplo` (estrela + círculo, desenhos geométricos próprios).

- **Método:** uma cor = um SVG com o mesmo enquadramento; cada camada é extrudada e as camadas se empilham. O ciclo gera uma parte por cor, apoiada na mesa, e a peça montada para conferência.
- **3MF colorido:** o OpenSCAD exporta cores, mas o Bambu Studio 02.08.04.57 ignora e carrega só a geometria. Caminho adotado: um STL por cor, filamento trocado por peça, uma placa por cor.
- **Regras novas:** espessura mínima da camada de cor (0,8 mm, provisória) e ausência de interferência (volume montado = soma das partes).
- **Medidas:** estrela 36 x 34 x 3 mm, 1,26 g, 3 min 08 s; círculo 12 x 12 x 2 mm, 0,33 g, 1 min 23 s (perfil padrão, PLA Basic).
- **Testes:** 253 passam. Não impresso ainda.

Base para o Bloco 3 (SVG do desenho da filha, com protocolo de autoria) e para a calculadora de preço da Fase 5 (ainda sem nota). Ver [[Registro - Laboratório Bambu Studio]], [[Letreiro PAPAI v2]], [[Impressão 3D com IA - MOC]].
