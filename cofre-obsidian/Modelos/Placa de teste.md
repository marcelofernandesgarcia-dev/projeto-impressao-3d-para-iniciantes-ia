---
tags: [impressao-3d, modelo]
criado: 2026-09-24
status: modelado-e-verificado
tipo: modelo
data: 2026-09-24
resumo: Placa de identificação paramétrica com texto "TESTE" em relevo e dois furos escareados para parafuso M4. Primeiro modelo do projeto (Fase 2).
---
# Placa de teste
Índice: [[Impressão 3D com IA - MOC]] · Plano: [[Plano de Ação - Impressão 3D]] · Impressora: [[Bambu Lab A1 mini - Restrições de projeto]]

Placa de identificação paramétrica com texto "TESTE" em relevo e dois furos escareados para parafuso M4. Primeiro modelo do projeto (Fase 2).

## Arquivos (repositório `C:\Users\marce\Projetos\impressao-3d`)
- `modelos/placa_teste.scad`: modelo; módulos `placa()` e `texto_relevo()`; variável `parte` = `tudo`, `placa` ou `texto` (texto separado permite trocar de cor por camada).
- `scripts/gerar.ps1`: exporta STL e PNG, mede o bounding box e checa o volume de 180 mm.
- Saídas em `stl/` (fora do Git, reproduzíveis).

## Parâmetros
| Parâmetro | Valor |
|---|---|
| Placa | 150 x 50 x 3 mm, cantos de 5 mm |
| Texto | "TESTE", Liberation Sans Bold, tamanho 18, relevo de 1 mm |
| Furo | parafuso 4 mm + folga 0,25 mm = 4,25 mm (a folga era 0,3 mm até 26/09/2026), a 10 mm das extremidades |
| Escareado | cabeça de **7,5 mm** (provisório, conferir com o parafuso real), cone de 90 graus |
| Parede sob o escareado | 1,4 mm (mínimo adotado: 1,2 mm) |

## Decisão de projeto
O roteiro previa escareado de 8 mm. Com 3 mm de espessura, isso deixa 1,15 mm sob o furo, abaixo do mínimo de 1,2 mm. Adotado 7,5 mm. O modelo tem `assert` que **reprova a renderização** se a parede ficar abaixo do mínimo; testado com 8 mm: falha com a mensagem esperada.

## Verificações (24/09/2026)
| Parte | X x Y x Z (mm) | Z |
|---|---|---|
| Peça completa | 150 x 50 x 4 | 0 a 4 |
| Placa | 150 x 50 x 3 | 0 a 3 |
| Texto | 79,3 x 17,7 x 1 | 3 a 4 |

- Motores Manifold e CGAL geram STL válido e com as mesmas medidas (triângulos diferem: 2256 e 2512).
- OpenSCAD: `Status: NoError`, `Genus: 2` (dois furos).
- Bambu Studio abriu o STL: 150 x 50 x 4 mm, 22.914,9 mm³ (STL do motor CGAL).
- O texto fica a mais de 20 mm dos furos.

## Fatiamento no Bambu Studio (24/09/2026)
Perfil: **Bambu Lab A1 mini**, bico 0,4 mm, `0.20mm Standard @BBL A1M`, PLA Basic (valores padrão do programa; nada foi alterado).

| Resultado | Valor |
|---|---|
| Camadas | 20 (altura total 4,00 mm) |
| Filamento | 6,18 m, 18,73 g |
| Tempo de impressão do modelo | 26 min 8 s |
| Preparo | 5 min 58 s + 9 s |
| Tempo total estimado | 32 min 17 s |
| Custo mostrado pelo programa | 0,30 (moeda e preço do filamento são padrão do programa, não conferidos) |

Uso nas fases seguintes: estes números (tempo e gramas) são a entrada da calculadora de preço.

## Pendências
- Estimativas são do fatiador; a confirmação real depende da impressora.
- Preço do filamento e moeda do programa não conferidos; a calculadora usará parâmetros do usuário.
- Diâmetro real do parafuso escareado a confirmar.
- Impressão real só após a compra da impressora.