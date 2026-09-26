---
tags: [impressao-3d, estudo, cor]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: Análise de duas imagens de chaveiros em duas cores enviadas pelo usuário; o que elas mostram, por que o teste do robozinho ficou longe do esperado e técnicas a aplicar (a validar).
fonte: mensagem do usuário em 26/09/2026 com as referências arquivadas em Referências/
---
# Chaveiros em duas cores: análise de duas referências (26/09/2026)
Índice: [[Impressão 3D com IA - MOC]] · Teste que motivou o estudo: [[Chaveiro robozinho]] · Referências: [[Chaveiro preto e branco em relevo (modelo SUA LOGO AQUI)]] e [[Chaveiros LÓTUS em duas cores, cores invertidas]]

O usuário avaliou o teste do robozinho como bom para teste, **porém longe do objetivo esperado**, e enviou duas referências para ampliar o conhecimento e as técnicas. Nenhum modelo novo foi criado neste estudo.

## O que as imagens mostram (só o que se vê)
**Escudo "SUA LOGO AQUI"** ([[Chaveiro preto e branco em relevo (modelo SUA LOGO AQUI)]])
- Forma de escudo com cantos chanfrados e aba de argola no topo.
- Base preta com um campo rebaixado; um **filete branco em relevo** acompanha o contorno por dentro; o texto branco, em letras grossas e arredondadas, também em relevo.
- Só duas cores, alto contraste, poucas formas grandes; a borda preta externa tem espessura visível e escalonada.
- Parece imagem de divulgação (o texto "SUA LOGO AQUI" é de exemplo); material e processo **não informados**.

**LÓTUS** ([[Chaveiros LÓTUS em duas cores, cores invertidas]])
- Dois chaveiros retangulares de cantos arredondados com aba e furo no topo, iguais em desenho e opostos em cor: base azul-marinho com arte amarela, base branca com arte preta.
- A arte (flor de lótus e a palavra LÓTUS) é **arte de linha**: traços de espessura quase uniforme, poucos elementos, em **relevo** sobre a base lisa; nas fotos aparecem linhas de camada.
- Não informado: tamanhos, altura do relevo, processo de troca de cor.

## Por que o robozinho ficou longe (leitura do assistente, a confirmar)
1. **Tipo de imagem.** As duas referências são **gráficas**: poucas formas, alto contraste, traços de espessura uniforme, pensadas para duas cores. A imagem do robô é uma **ilustração com gradientes, brilhos, textura e muitos detalhes**; ao reduzi-la a silhueta e degraus, perdemos justamente o que dá o caráter (dedos, antenas, barba, gravata).
2. **Onde a cor fica.** Nas referências a segunda cor é **camada por cima da base** (arte em relevo); no teste em duas etapas, o branco era uma figura encaixada em bolso, com muitas fendas e peças soltas (olhos, sorriso).
3. **Estrutura.** Nas referências há um **contorno/moldura** definindo a forma; no robô, o contorno preto ficou apenas como borda externa.

## Técnicas a aplicar (a validar em teste; nada disto foi impresso)
- **Duas cores por altura, com pausa de camada:** imprimir a base na cor 1 até a altura da base e, na pausa, trocar o filamento para imprimir a arte em relevo na cor 2. Serve às duas referências (arte por cima da base) e à A1 mini de uma cor. O projeto já tinha a técnica como **"a validar"** (vídeo de 24/09/2026; ver [[Estudo de quatro vídeos e plano da skill - 24-09-2026]]); falta testar no Bambu Studio a inserção da pausa na camada e o comportamento real da impressora.
- **Arte de linha com espessura mínima:** traço de 1,2 mm ou mais (parede mínima do projeto), relevo de 0,8 mm ou mais (camada de cor mínima, valor provisório); evitar linhas mais finas.
- **Moldura/filete:** contorno em relevo acompanhando a forma, como no escudo, para dar acabamento e proteger a arte.
- **Formas gráficas e poucas peças:** simplificar a arte antes de modelar (vetor, contornos fechados), sem peças soltas.
- **Cores invertidas:** o mesmo desenho em dois pares de cor (como no LÓTUS) usa os mesmos arquivos, trocando só a ordem das cores.
- **Aba e furo da argola:** aba integrada à base, com furo e parede mínima em volta.

## Caminhos possíveis para o robozinho (a escolher pelo usuário; não construídos)
- **A. Robô como arte de linha:** vetorizar os contornos escuros da própria ilustração como traços em relevo (cor 2) sobre uma base lisa (cor 1), com moldura, por pausa de camada.
- **B. Robô como silhueta gráfica:** silhueta cheia na cor 2 sobre um escudo ou placa na cor 1, com poucos detalhes vazados (viseira, olhos, barba).
- **C. Novo tema gráfico:** aplicar a técnica a um logotipo ou desenho já gráfico, e voltar ao robô depois.

## Limites
- As duas imagens são de terceiros (uso como referência, sem redistribuição); direitos incertos.
- Espessuras e alturas acima são **provisórias** até haver peça impressa.
- Este estudo não altera regras das skills; as técnicas só entram nas skills depois de validadas em teste e aprovadas pelo usuário.
