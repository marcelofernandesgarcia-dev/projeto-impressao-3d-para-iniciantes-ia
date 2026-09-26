---
tags: [impressao-3d, impressora]
criado: 2026-09-24
atualizado: 2026-09-24
status: parcialmente-verificado
tipo: guia
data: 2026-09-24
resumo: Restrições da impressora Bambu Lab A1 mini usadas no projeto; valores vêm de resultados de busca das páginas oficiais (bloqueadas ao acesso direto), a reconferir antes da compra.
fatos:
  - volume de impressão X (mm) = 180 <- config/projeto.json#impressora.volume_mm.0
  - parede mínima (mm) = 1.2 <- config/projeto.json#regras.parede_minima_mm
---
# Bambu Lab A1 mini - Restrições de projeto
Voltar ao [[Impressão 3D com IA - MOC]].

## Verificado em fonte oficial (24/09/2026)
| Parâmetro | Valor | Fonte |
|---|---|---|
| Volume de impressão | 180 x 180 x 180 mm | Página oficial de especificações técnicas da Bambu Lab (bambulab.com/en/a1-mini/tech-specs), via resultado de busca |
| Temperatura máxima do bico | 300 °C | Mesma fonte |
| Temperatura máxima da mesa | 80 °C | Mesma fonte |
| Materiais sem câmara fechada | PLA, PETG, TPU e suportes correspondentes | Wiki oficial (FAQ do A1 mini), via busca |
| Não recomendados | ABS, ASA, PC, PA, PET (exigem mesa e câmara mais quentes) | Wiki oficial, via busca |
| Câmara | A Bambu Lab não recomenda fechar o A1 mini | Wiki oficial, via busca |

Limitação: as páginas foram bloqueadas ao acesso direto (HTTP 403/402); os valores vêm do texto dos resultados de busca das páginas oficiais. Reconferir no site antes da compra.

## Provisório (roteiro do usuário, sem fonte verificada)
| Parâmetro | Valor |
|---|---|
| Parede mínima | 1,2 mm (ideal 2 mm) |
| Folga de furos | 0,25 mm (tipo close da tabela informada pelo usuário em 26/09/2026; antes 0,3 mm provisório) |
| Balanço | até 45 graus |

Regra: peça maior que o volume é dividida em módulos com encaixe. Validar os parâmetros com impressão real após a compra.