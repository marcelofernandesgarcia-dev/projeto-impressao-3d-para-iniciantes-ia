# Letreiro "FAMÍLIA" (duas cores, em pé)

Modelo `modelos/letreiro_familia.scad`. Uso: `python scripts/ciclo.py letreiro_familia --conjunto A_bloco`

![Variante B com nomes em letra cursiva (marcadores NOME1 a NOME4)](letreiro-familia.png)

> Regra do projeto: uso e cunho pessoal (ver `CLAUDE.md`). Os **nomes reais ficam só em `params/letreiro_familia.local.json`, fora do Git**. Neste repositório, nos testes e nesta documentação aparecem apenas os marcadores NOME1 a NOME4.

## A ideia (rascunho do autor)
- A palavra **FAMÍLIA** (preta) é a **base principal** e apoia na mesa.
- O **coração** (vermelho) nasce da linha de base da palavra e sobe por trás dela.
- Os **quatro nomes** (pretos) ficam dentro do coração, à direita, e se **ligam ao fim da palavra**: uma haste sobe da última letra, vira para a espinha dos nomes. Toda a escrita preta é **uma peça só**.

## Peças (uma cor por impressão, sem AMS)
| Peça | Cor | Conteúdo |
|---|---|---|
| `coracao` | vermelho | coração de 12 mm, com rebaixo de 4 mm no formato da escrita (folga 0,15 mm por lado, provisória) |
| `escrita` | preto | palavra (44 mm de profundidade, para o letreiro parar em pé), acento, faixa na linha de base, nomes (18 mm), haste e espinha |

## Variantes (`params/letreiro_familia.json`)
| Conjunto | Layout | Nomes |
|---|---|---|
| `A_bloco` | coração grande atrás da palavra | letra de forma (Liberation Sans Narrow Bold, licença aberta) |
| `A_cursiva` | idem | cursiva (Segoe Script Bold, Microsoft: conferir a licença antes de vender) |
| `B_bloco`, `B_cursiva` | coração ao lado, saindo do fim da palavra | idem |
| `C_uma_linha` | rascunho C (tudo em uma linha) | **reprovado de propósito**: 333 mm, não cabe na mesa de 180 mm |

"Liga" nos nomes: cada nome ganha uma faixa de 1,6 mm na linha de base (recortada pelo próprio texto) que une as letras sem apertá-las até se sobreporem. A "liga" cursiva natural da fonte também ajuda, mas não basta sozinha.

## Verificações (todas as variantes aprovadas, inclusive com nomes reais)
- Cada cor é uma peça única e fechada; sem suporte; volume montado = soma das partes (sem interferência).
- Em pé: ângulo de tombamento de 18 a 19 graus (mínimo provisório: 15). Com palavra de 32 mm de profundidade a variante B ficava em 14,8 graus e foi reprovada; a palavra foi aprofundada para 44 mm.
- Cabe em 180 mm: montado com 116 a 154 mm de largura conforme a variante e os nomes.

## Estimativa do fatiador (variante A, letra de forma, nomes reais; PLA Basic, 0.20mm Standard)
| Placa | Peça | Peso | Tempo de impressão |
|---|---|---|---|
| 1 | escrita preta | 69,31 g | 2 h 37 min |
| 2 | coração vermelho | 40,13 g | 1 h 00 |

São estimativas do programa; a confirmação depende de imprimir. Nada foi impresso.

## Referências de IA (Gemini) recebidas
O autor enviou imagens geradas por IA como inspiração: letras em bronze com acento, coração translúcido com nomes em cursiva com arabescos, argola de bronze por trás e base redonda de ardósia. **As imagens estão arquivadas só no cofre local** (`Impressão 3D/Referências/2026-09-24_gemini-familia`), junto com o rascunho do autor (`2026-09-24_rascunho-familia`); nunca no Git. Ideias aproveitáveis, a decidir: base redonda escura (terceira peça, mais estabilidade), argola como elemento extra, coração em filamento translúcido. A imagem grafou um dos nomes diferente do informado ao projeto; vale o nome informado.

## Pendências
- Licença da fonte Segoe Script (só a variante cursiva).
- Folga de encaixe e limite de tombamento a validar numa peça impressa.
- Estilo de fonte, não o traço do desenho à mão (vetorização = Bloco 3).

## Avaliação do autor (24/09/2026)
O resultado **não ficou como o autor esperava**, mas o teste foi considerado **válido**. O que exatamente diferiu da expectativa ainda será informado pelo autor; a próxima iteração parte disso e das referências de IA (base redonda, argola, coração translúcido).
