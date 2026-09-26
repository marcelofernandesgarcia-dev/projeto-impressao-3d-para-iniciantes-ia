---
tags: [impressao-3d, modelo, letreiro, luz-interna]
data: 2026-09-25
tipo: modelo
status: ativo
resumo: Letreiro FAMÍLIA v2 em dois produtos, um com luz de disco e outro com luz de haste; base redonda preta, escrita preta, coração vermelho translúcido com luz interna; 150 mm de largura; aprovado no ciclo com as medidas da luz em hipótese; nunca impresso nem apresentado nos programas.
fatos:
  - maturidade do produto com disco = M2 <- params/letreiro_familia_v2_disco.meta.json#maturidade
  - maturidade do produto com haste = M2 <- params/letreiro_familia_v2_haste.meta.json#maturidade
  - criticidade do produto com disco = C0 <- params/letreiro_familia_v2_disco.meta.json#criticidade
---
# Letreiro FAMÍLIA v2 (disco e haste)

Sucede o [[Letreiro FAMÍLIA]] (v1) com a proporção do rascunho arquivado (ver [[00 Índice de referências]]). Segue a [[Regra do projeto - Uso pessoal]]: nomes reais só em `params/*.local.json`.

## Decisões do usuário (25/09/2026)
- Fica sobre a mesa; **150 mm de largura**; filamentos vermelho translúcido e preto; base redonda; impressora de **uma cor**; **luz interna possível**.
- Fazer **dois produtos**, um para cada luz: (A) disco do kit de LED para Bambu Lab (anúncio enviado em link) e (B) luminária USB de 7 cores com haste (imagem arquivada em [[Imagem do LED para luz interna (FAMÍLIA v2)]]).

## Estrutura (quatro peças por produto, uma impressão por peça)
- **base** preta, disco de 170 mm, 5 mm de espessura, com fenda para a escrita, sulco para o coração e passagem do cabo (A) ou furo para a haste (B).
- **escrita** preta: palavra, quatro nomes e faixa da linha de base numa peça só (1 componente); a faixa desce 3 mm na fenda.
- **coração** vermelho translúcido: bandeja com parede frontal de 1,2 mm (a luz atravessa), aberta atrás e embaixo.
- **tampa** preta: fecha a bandeja por trás e segura a luz num rebaixo virado para a frente.
Código: `lib/letreiro_familia_v2.scad` e `lib/letreiro_familia_v2_comum.scad`; modelos `modelos/letreiro_familia_v2_disco.scad` e `..._haste.scad`. Ciclo: `python scripts/ciclo.py letreiro_familia_v2_disco` (e `_haste`).

## Impressão por cor (decisão do usuário, 25/09/2026)
A impressora tem **uma cor**; cada cor é impressa **separadamente** e montada depois. Três impressões por produto:
1. **Preto:** base (170 mm, ocupa a mesa sozinha).
2. **Preto:** escrita e tampa lado a lado (a soma das profundidades e a maior largura cabem nos 180 mm; conferido em teste).
3. **Vermelho translúcido:** coração.
Troca de filamento entre as impressões; nenhuma peça mistura duas cores.

## Medidas derivadas do rascunho (estimativas de foto sem escala)
Altura das letras 16,8 mm; palavra 99,5 mm; coração 82,6 x 49 mm (ponta abaixo da linha de base, cortada na base) subindo 1,5 H acima das letras; nomes a 9 mm da palavra (o rascunho indica 18 mm, mas o maior nome real não caberia nos 150 mm) e entrelinha de 8,6 mm (rascunho: 6,7 mm; o espaço extra é para a faixa de ligação de cada nome).

## O que NÃO é conhecido
As dimensões das duas luzes não foram informadas nem constam nos anúncios: disco 30 x 6 mm e cabeça 25 x 20 mm com haste de 8 mm são **hipótese**. Catálogo: `componentes/luz_disco_bambu.json`, `componentes/luz_haste_7cores.json`. Espessura da parede frontal (1,2 mm) e passagem da luz sem teste de impressão.

## Verificação no ciclo (25/09/2026)
Aprovado nos dois produtos. R1 (sem interferência da luz) e R2 (folga lateral de 0,4 mm) verificados **para as medidas em hipótese**; R3 (luz atravessa a parede), R4 (estabilidade em pé) e R5 (troca da luz por trás) pendentes de peça impressa. Ver [[03 Pendências]] e [[02 Decisões]].

## Avaliação do usuário e melhoria
Bom, mas abaixo do imaginado (25/09/2026). Análise e regras novas em [[Melhoria de design - lições do letreiro FAMÍLIA v2]].
