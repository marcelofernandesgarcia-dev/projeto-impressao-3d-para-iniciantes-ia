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

## Variante de duas etapas, preto e branco (exercício de 26/09/2026)
Pedido do usuário depois de ver a versão em relevo no Bambu Studio ("ficou bom, porém pode melhorar"; uma cor é aceitável): imprimir na mesma impressora em **duas etapas**, primeiro a base preta com o contorno da figura em negativo, depois a figura em branco sobre esse contorno.

- **Etapa 1, preto** (`parte="preto"`): base de 3,0 mm com borda preta de 1,2 mm em volta da figura (o contorno escuro da ilustração), argola e um **bolso** de 1,8 mm com o formato da figura. Fundo do bolso: 1,2 mm.
- **Etapa 2, branco** (`parte="branco"`): figura de 1,8 mm, impressa à parte e encaixada no bolso, rente à borda. Viseira e pneus ficam **vazados** e mostram o preto do fundo; a barba fica branca e liga cabeça e corpo. Olhos e sorriso são 3 peças brancas soltas. Total de 4 peças no arquivo branco.
- **Folga** do bolso: 0,25 mm diametral (tipo close da tabela do projeto, sem peça impressa).
- **Ciclo** (`python scripts/ciclo.py chaveiro_robozinho_duas_cores`): aprovado. Preto 47,891 x 49,783 x 3 mm; branco 45,417 x 37,333 x 1,8 mm; conjunto montado sem interferência. M2.
- **Bambu Studio** (perfil "Bambu Lab A1", não A1 mini; estimativa): placa 1 preto, 2,57 g, 7 min 41 s de impressão (14 min 21 s com preparo); placa 2 branco, 1,73 g, 5 min 54 s (12 min 24 s). Fatiado, **nada enviado à impressora**.
- **Não foi feito:** filamento branco e preto reais; a montagem depende de colar a figura no bolso e de colar as 3 peças pequenas; a cor "preto/branco" no Bambu aparece igual (perfil único PLA Basic).
- **Outra leitura possível do pedido, não construída:** empilhar o branco sobre uma base preta na mesma impressão, com pausa de troca de filamento por altura (não serve para cores no mesmo nível, como a viseira).
- **Lição do dia:** abrir o `.scad` no OpenSCAD não mostra o modelo; é preciso F5 e conferir por captura. Uma janela travada do Lenovo Vantage (processo sem resposta) cobria a área de visualização do OpenSCAD no notebook; foi minimizada sem sucesso (janela fantasma). Depende de o usuário fechar esse programa.

- **Atualização 26/09/2026 (mesma tarde):** o usuário autorizou encerrar o Lenovo Vantage travado; o processo foi encerrado e o OpenSCAD passou a mostrar o conjunto montado (F5, vista de topo) sem janela por cima. No conjunto, o verde é o preto do fundo aparecendo pela viseira e pelos pneus.

- **Prancha comparativa (26/09/2026):** `stl/pranchas/chaveiro_robozinho_x_referencia.html` e `.png` (fora do Git), com a referência recortada, o relevo (topo e inclinada) e as duas etapas (topo e inclinada). Leitura do assistente, a confirmar pelo usuário no checklist de fidelidade: a silhueta e a posição de viseira, olhos, barba e pneus batem com a referência; **faltam** as bolinhas das antenas, os dedos separados, os fones detalhados, a gravata-borboleta, a placa CHATBOT e a textura da barba (a barba virou uma mancha lisa). A vista de topo do relevo não mostra os degraus (fica de uma cor só); os degraus aparecem na vista inclinada. Checklist de fidelidade ainda **não preenchido** pelo usuário; a maturidade segue M2.

- **Avaliação do usuário (26/09/2026):** bom como teste, porém **longe do objetivo esperado**. Enviou duas referências de chaveiros em duas cores; análise e técnicas em [[Chaveiros em duas cores - análise de duas referências - 26-09-2026]]. Nenhum modelo novo foi criado; o caminho seguinte depende da escolha do usuário.
