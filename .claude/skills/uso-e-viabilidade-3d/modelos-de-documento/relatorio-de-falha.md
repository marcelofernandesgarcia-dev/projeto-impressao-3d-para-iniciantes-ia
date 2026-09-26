# Relatório de falha física: <nome da peça> (<data>)

Preencher quando uma peça **impressa** quebrar, empenar, soltar, não encaixar ou falhar de qualquer modo. Nasceu do caso do funil de garrafa PET em PETG (notebook "Fronteiras da Impressão 3D", pesquisa do usuário, natureza informado): o laço "imprimir, testar, relatar, refatorar o código" só funciona se o relato for preciso. Nada aqui vale antes de a primeira peça ser impressa; não invente resultado de teste.

## 1. O que aconteceu
| Campo | Preencher |
|---|---|
| Peça, versão e conjunto de parâmetros | `modelos/<nome>.scad`, `params/<nome>.json` (conjunto) |
| Onde exatamente falhou (local e tipo de quebra ou defeito) | ex.: quebrou na junção do bocal ao remover o suporte |
| Quando (durante a impressão, na remoção do suporte, na montagem, no uso) | |
| Foto da falha (arquivar no cofre, fora do Git) | |

## 2. Condições de impressão
| Campo | Preencher |
|---|---|
| Material e cor | PLA / PETG / outro |
| Bico, camada, paredes, infill, suporte | ex.: bico 0,4 mm; camada 0,20 mm |
| Orientação na mesa e face voltada para a mesa | |
| Projeto do Bambu Studio usado | arquivo `.3mf` salvo pelo Bambu Studio |

## 3. Medidas reais (natureza medido: método, instrumento, data)
| Cota | Projetada | Medida | Método |
|---|---|---|---|
| | | | |

## 4. Causa provável (DfAM)
Marque o que se aplica e explique com a medida acima. Nada de causa presumida sem medida ou foto.
- [ ] parede fina demais ou transição em degrau reto
- [ ] suporte que grudou (comum em PETG) ou marcas de suporte
- [ ] folga fora do tipo de encaixe (press, close, slide, loose)
- [ ] esforço no eixo Z (entre camadas)
- [ ] orientação ruim, curva ou aresta na mesa
- [ ] material errado para o uso
- [ ] outra: ______

## 5. Correção proposta no código
| Item | Antes | Depois | Requisito ou teste que passa a cobrir |
|---|---|---|---|
| ex.: espessura da parede na junção | 1,6 mm | 2,0 mm | `params/<nome>.requisitos.json` |
| ex.: degrau de 90° | degrau | cone inclinado (sem suporte) | ciclo: balanço abaixo de 1 mm² |

## 6. Depois da correção
- [ ] ciclo verde e requisitos revistos (`python scripts/ciclo.py <nome>`)
- [ ] quatro vistas geradas (`python scripts/vistas.py`)
- [ ] apresentada nos programas, com narração
- [ ] nova impressão: resultado ______ (só então a maturidade pode subir)
- [ ] lição registrada em `catalogo-problemas.md` e em `ebook/erros.json`

**Resultado do relatório:** corrigido / novo teste necessário / abandonado (motivo): ______
