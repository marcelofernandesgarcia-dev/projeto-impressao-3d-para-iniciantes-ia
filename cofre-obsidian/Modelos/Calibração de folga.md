---
tags: [impressao-3d, modelo, calibracao]
criado: 2026-09-24
status: preparado-nao-executado
tipo: modelo
data: 2026-09-24
resumo: Duas placas de 82 x 26 mm que imprimem deitadas, sem suporte, para descobrir qual folga faz um pino de 5 mm entrar no furo sem ficar frouxo.
---
# Calibração de folga
Índice: [[Impressão 3D com IA - MOC]] · Registro: [[Registro - Fase 4b - Calibração e análise de STL]] · Módulos: [[Encaixe pino e soquete]]

Duas placas de 82 x 26 mm que imprimem deitadas, sem suporte, para descobrir qual folga faz um pino de 5 mm entrar no furo sem ficar frouxo.

| Placa | Medidas (mm) | Conteúdo |
|---|---|---|
| Soquetes | 82 x 26 x 4,6 | 6 furos com folgas por lado de 0,05; 0,10; 0,15; 0,20; 0,25; 0,30, rótulos em relevo, entrada chanfrada em cima |
| Pinos | 82 x 26 x 8 | 6 pinos de 5 mm x 4 mm, mesmos rótulos |

- Verificado: cada placa é uma peça só, malha fechada, 0 mm2 de balanço; volumes conferidos a 0,05% contra fórmulas.
- Bambu Studio (A1 mini, 0.20 mm, PLA Basic), as duas placas: 4,08 m, 12,37 g, 22 min 43 s de impressão, 29 min 14 s no total.
- **Regra:** folga no modelo OU compensação do fatiador, nunca as duas (a folga dobra). `folga_encaixe` = 0,25 mm (tipo close, desde 26/09/2026; antes 0,3 mm) é diametral = 0,125 mm por lado.
- Procedimento completo: `docs/calibracao-folga.md` no repositório.
- **Não executada**: depende da compra da impressora. A faixa vem de vídeos de referência, não do fabricante.