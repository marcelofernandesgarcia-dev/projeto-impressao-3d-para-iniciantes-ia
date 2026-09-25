---
tags: [impressao-3d, modelo]
criado: 2026-09-24
status: modelado-e-verificado
tipo: modelo
data: 2026-09-24
resumo: Placa de 300 x 50 x 8 mm dividida em A e B por meia-junta com 2 pinos e soquetes. Cada metade cabe nos 180 mm do A1 mini mesmo com a peça montada maior que isso.
---
# Placa dividida (300 mm em duas metades)
Índice: [[Impressão 3D com IA - MOC]] · Módulos: [[Encaixe pino e soquete]] · Registro: [[Registro - Fase 4 - Biblioteca de módulos]]

Placa de 300 x 50 x 8 mm dividida em A e B por meia-junta com 2 pinos e soquetes. Cada metade cabe nos 180 mm do A1 mini mesmo com a peça montada maior que isso.

| Parte | Medidas (mm) | Volume (mm3) |
|---|---|---|
| A (com pinos) | 174 x 50 x 8 | 64.892,8 |
| B (com soquetes) | 150 x 50 x 8 | 55.070,2 |
| Montada (vista de conferência) | 300 x 50 x 8 | 119.963,0 |

- A imprime como modelada (pinos para cima). **B é virada 180°** (`imprimir = true`): a aba fica na mesa e os soquetes abrem para cima. Sem virar, a verificação de balanço reprova (testado).
- O volume montado bate com o cálculo analítico (placa cheia menos o vazio líquido dos soquetes) a 0,002%.
- Balanço além de 45°: 0 mm² em A e B.
- Bambu Studio (A1 mini, 0.20 mm Standard, PLA Basic, suporte desligado), A e B juntas: 18,52 m, 56,12 g, 1 h 6 min de impressão, 1 h 13 min no total. Aviso sério do programa: conflito de caminhos entre as peças (camada 26), ligado ao posicionamento; espaçar mais antes de imprimir.
- Folgas de encaixe e de junta **provisórias**; sem impressora não foi possível validar o ajuste.