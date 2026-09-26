---
tags: [impressao-3d, modelo]
criado: 2026-09-26
status: modelado-e-verificado
tipo: modelo
data: 2026-09-26
resumo: Chaveiro em relevo, uma cor, do robozinho de uma imagem de referência; teste de 26/09/2026, M2, nunca impresso.
---
# Chaveiro robozinho
Índice: [[Impressão 3D com IA - MOC]] · Decisões: [[02 Decisões]] · Impressora: [[Bambu Lab A1 mini - Restrições de projeto]]

Teste de chaveiro pedido pelo usuário em 26/09/2026, usando **só o robô** da imagem [[Robozinho chatbot com barba (referência de chaveiro)]] (sem balões, ícones nem plataforma).

## Decisões do usuário (26/09/2026)
Relevo (não volume redondo), 50 mm de altura total, argola no topo da cabeça, só a forma (uma cor).

## O que foi feito
- Contorno tirado da imagem por recorte automático (OpenCV); regiões de relevo (viseira, olhos, barba, gravata, fones, pneus) marcadas à mão sobre a imagem. **Proporções estimadas sem escala, a confirmar.**
- Três degraus: base 3,0 mm com a silhueta inteira; +1,0 mm em tudo menos a viseira (rebaixada), com olhos e sorriso; +1,0 mm em barba, gravata, fones e pneus. Total 5 mm. Cada camada está contida na de baixo (sem balanço).
- Antenas e dedos engrossados até a parede mínima de 1,2 mm; fendas menores que 0,8 mm fechadas; detalhes finos da imagem (dedos, textura da barba, texto CHATBOT) perdidos de propósito.
- Argola de 10 mm com furo de 5 mm, na espessura da base, fundida ao topo da cabeça.

## Arquivos (repositório `C:\Users\marce\Projetos\impressao-3d`)
`modelos/chaveiro_robozinho.scad`, `params/chaveiro_robozinho.*` (json, meta, esperado), `assets/svg/chaveiro_robozinho_camada_1..3.svg` e `_enquadramento.json`, `scripts/silhueta_svg.py`.

## Resultado do ciclo
`python scripts/ciclo.py chaveiro_robozinho`: aprovado. 47,889 x 49,917 x 5 mm, 1 componente, sem suporte, cabe na mesa. Maturidade **M2**, criticidade C0. STL importado no Bambu Studio (volume 4707,74 mm³). Os valores esperados do arquivo `.esperado.json` foram tirados desta primeira geração e servem como base de regressão, não como prova de fidelidade.

## Limites e pendências
- Origem da imagem (usuário, IA ou terceiros) **a confirmar**; marcada como `imagem_de_ia`: uso pessoal, sem venda.
- Fidelidade não validada: falta o usuário olhar a peça nos programas e preencher o checklist de fidelidade. Sem isso não sobe de M2.
- Sem fatiamento nem impressão; espessura, camadas e furo são provisórios.
- No Bambu Studio aparece o perfil "Bambu Lab A1" (mesa maior), e não A1 mini; não alterei a configuração.
- A segunda variante e a prancha comparativa com a imagem (skill `ideia-para-peca-3d`, etapas 4 e 6) ainda não foram feitas.
