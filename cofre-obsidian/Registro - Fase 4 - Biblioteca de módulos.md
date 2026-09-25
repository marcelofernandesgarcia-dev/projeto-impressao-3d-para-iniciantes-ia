---
tags: [impressao-3d, registro, biblioteca]
criado: 2026-09-24
status: concluida
tipo: registro
data: 2026-09-24
resumo: Biblioteca de módulos paramétricos: texto em relevo, argola de chaveiro, moldura, base de standee e encaixe pino e soquete.
---
# Registro - Fase 4: biblioteca própria
Voltar ao [[Impressão 3D com IA - MOC]] · [[Plano de Ação - Impressão 3D]] · anterior: [[Registro - Fase 3 - Automação do ciclo]]

## Entregue (repositório `C:\Users\marce\Projetos\impressao-3d`, commit `e5f6492`)
- Módulos: [[Texto em relevo]], [[Argola de chaveiro]], [[Moldura]], [[Base de standee]], [[Encaixe pino e soquete]].
- Modelos: [[Placa dividida]] e `exemplo_biblioteca` (chaveiro 69,5 x 25 x 4; suporte 70 x 20 x 10; moldura 72 x 52 x 5 mm).
- `scripts/malha.py`: leitura de STL binário, volume e área em balanço. Testes: 111, todos passando; `py_compile` sem erro. Linter e tipos: não há ferramenta instalada.
- Escopo: nenhum desenho da filha entrou (Bloco 3).

## Descobertas
| Achado | Detalhe |
|---|---|
| Refatoração sem efeito | A placa de teste usa a biblioteca e gera STL idêntico byte a byte (mesmos SHA-256). |
| Volume cruzado | Volume calculado em Python (22.914,887 mm3) coincide com o do Bambu Studio (22.914,9 mm3). |
| Erros de fórmula no meu teste | Chanfro do soquete (0,6 mm por lado, não 0,3) e profundidade do soquete (2,8 mm, não 3,2): o teste inicial passava por tolerância frouxa. Corrigido e apertado para 0,002%. |
| Aproximação poligonal | `$fn = 64` reduz a área dos círculos em 0,16% (fator 0,99839); o teste passou a incorporar o fator. |
| "Sem suporte" | O Bambu Studio vem com suporte desligado, então o fatiamento não prova. Criada verificação geométrica de balanço: 0 mm2 em todas as peças da biblioteca; metade B sem virar reprova. |
| Conjuntos de parâmetros | Dois conjuntos de erro que criei estavam válidos (aba de 8 mm e 5 pinos). Achado ao medir o código de saída. |
| Bordas de ponto flutuante | Comparações decimais em `assert` do OpenSCAD falham exatamente nas bordas; testar com margem de 0,01 mm. |
| Resíduo | STLs de um teste anterior ficaram em `stl/` e apareceram no Bambu Studio com 5 pinos; regenerados. |

## Não validado
Folgas e paredes (provisórias), estabilidade da base, fatiamento individual do chaveiro, suporte e moldura, impressão real.

## Próximo
Fase 5: calculadora de preço (peça física), com tempo e gramas lidos do `.3mf` fatiado.