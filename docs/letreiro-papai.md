# Letreiro "PAPAI é fo#a!"

Primeiro letreiro do projeto, feito a partir de um rascunho do usuário (24/09/2026): **PAPAI** grande e a frase **"é fo#a!"** menor, emendada na base, à direita. O texto foi confirmado pelo usuário como PAPAI.

![Vista inclinada](letreiro_papai.png)

## Como foi feito
- `modelos/letreiro_papai.scad`, com `lib/texto_unido.scad` (novo módulo `texto_unido_2d`). Fonte Liberation Sans Bold; **não calca o traço à mão** (isso é o pipeline de SVG do Bloco 3).
- Uma peça só, impressa como modelada (fundo na mesa), sem suporte: letras de 10 mm sobre um fundo em contorno de 3 mm.
- Gerar: `python scripts/ciclo.py letreiro_papai`. O ciclo confere uma peça, malha fechada, 0 mm² de balanço e que cabe nos 180 mm.

## Resultado verificado
| Item | Valor |
|---|---|
| Medidas | 166,6 x 33,8 x 10 mm |
| Peças | 1 (malha fechada) |
| Volume | 27.163 mm3 |
| Bambu Studio (A1 mini, 0.20 mm Standard, PLA Basic, sem suporte) | 6,70 m, 20,31 g, 43 min 43 s de impressão, 50 min 4 s no total |

## Decisões de projeto (e por quê)
1. **Letras quase encostadas (espaçamento 0,8), não fundidas.** Com 0,75 as letras fundiam, mas P e A viravam um bloco e o texto perdia legibilidade. O fundo faz a ligação.
2. **Frase separada do "I" por 1,5 mm.** Sobrepor a frase ao "I" formava um "L" no fim de PAPAI.
3. **Fundo por fechamento** (dilata e encolhe): a primeira versão, com contorno simples, deixava **2 peças**, porque o espaço entre "é" e "fo#a!" (5,5 mm) é maior que 2 x 1,5 mm de contorno. O ciclo acusou. Um teste de regressão (`sem_fechamento`) protege isso.
4. **Tamanhos:** PAPAI 32 e frase 16 foram escolhidos para caber nos 180 mm com folga; com PAPAI 36 e frase 18 a peça passaria do volume.

## Como mudar
Parâmetros no topo do `.scad` (ou em `params/letreiro_papai.json`): `palavra`, `frase`, tamanhos, `espacamento_*`, `x_frase` (posição da frase; medir com o texto novo), `altura`, `altura_fundo`, `contorno`, `fecha`, `arredondamento`. Ao mudar o texto ou o tamanho, medir de novo a largura de PAPAI e ajustar `x_frase`.

## Pendências e limites
- Licença da fonte (Liberation Sans) a conferir antes de vender o arquivo ou a peça.
- O rascunho traz letras à mão com laços; esta versão usa fonte, então o **estilo do traço não é o do desenho**. Para reproduzir o traço, o caminho é vetorizar o desenho (Inkscape) e extrudar o SVG (Bloco 3).
- Não foi impresso (sem impressora). Estabilidade em pé e acabamento não validados.
- O conteúdo da frase tem linguagem informal; marketplaces podem restringir se for vender.
