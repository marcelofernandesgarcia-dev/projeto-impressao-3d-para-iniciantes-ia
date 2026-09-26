---
tags: [impressao-3d, estudo, cor]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: Mapa das técnicas de cor e relevo vistas nas referências (as duas do usuário e o acervo web de 220 imagens), com evidência, o que exigem e o que a A1 mini de uma cor consegue; tudo a validar.
fonte: mensagens do usuário em 26/09/2026; títulos e imagens do acervo em Referências/Web; testes do chaveiro robozinho
---
# Mapa de técnicas de cor e relevo
Índice: [[Impressão 3D com IA - MOC]] · Acervo: [[Referências web - índice]] · Ficha: [[Ficha de estudo de referência]] · Estudo anterior: [[Chaveiros em duas cores - análise de duas referências - 26-09-2026]] · Teste: [[Chaveiro robozinho - escudo preto e branco]]

**Status: proposta.** Nada aqui foi impresso. A coluna "Evidência" separa o que a fonte **diz** (título ou texto na imagem) do que eu **vi** nas miniaturas e do que é **hipótese**. A impressora do usuário é de uma cor, sem AMS ([[Bambu Lab A1 mini - Restrições de projeto]]).

| # | Técnica | Evidência no acervo | Exige | A1 mini de uma cor |
|---|---|---|---|---|
| 1 | **Arte em relevo sobre base, cores por altura** (base numa cor, arte por cima em outra, com troca de filamento numa camada) | As duas referências do usuário (escudo SUA LOGO AQUI; LÓTUS); chaveiros Sharingan e Jeep (visto: base escura com desenho ou letras em outra cor); título "Sharingan Keychains – AMS + Non-AMS Versions" | Pausa de camada ou AMS | Possível por pausa de camada, **a validar** (o fatiador aceitou o marcador; a impressora não foi testada) |
| 2 | **Linha ou filete em outra cor** ao longo do contorno | Visto: suporte de fones "Multicolor Headphone Stand (no AMS!)" com filete amarelo no contorno; título diz "no AMS" | Depende de como foi feito (**hipótese**: cor por altura) | A validar |
| 3 | **Peças separadas de cores diferentes, montadas** | Título "NO AMS + MULTICOLOR MULTIPART" (IronMan); texto na imagem "2 PRINT PROFILES: NO AMS + MULTIPART MULTICOLOR"; capacetes e figuras multipartes | Várias impressões e montagem | Possível (uma cor por impressão), com mais trabalho e risco de peça solta |
| 4 | **Blocos de cor por peça** (pixel art, cubos de cores, quebra-cabeças) | Títulos "Rubik Style Cube Puzzle Style Colorblock", "Smooth Color Stacking Puzzle"; visto: cubos e blocos de cores | Uma peça por cor | Possível |
| 5 | **Peças trocáveis** (ícones, tampas) | Título "Deej case with swappable icons" | Uma peça por cor e encaixe com folga | Possível; folga por tipo de encaixe já está no projeto (provisória) |
| 6 | **Uma cor, forma ou textura como diferencial** (vasos em modo vaso, voronoi, ripado) | Muitos vasos, luminárias e porta-incensos do acervo; título "Voronoi Incense Holder XL \| No Supports \| No AMS" | Nada além de uma cor | Possível |
| 7 | **Litofania** (imagem em espessura variável, luz por trás); versão colorida em camadas de CMYK | Títulos "Multicolor Earth Lithophane - four colors", "Color Lithophane", "Bambu CMYK Backlight Board" | Uma cor branca (simples); várias cores em camadas (colorida) | Simples: possível; colorida: **a estudar**, exige várias trocas |
| 8 | **Filamento multicolor de bobina** (gradiente ou arco-íris sem trocar) | Títulos "Multi color filament (dual, tri, quad)" e visto: quebra-cabeça "Rainbow"; **hipótese**: bobina multicolor, não confirmada em cada modelo | Bobina especial | Possível, fora do controle do desenho |
| 9 | **Testes de cor** (Benchy em 2 e em 4 cores, teste rápido de AMS) | Títulos "Benchy Easy 2 Colors", "4-colors Benchy (AMS test)", "Quick AMS Color Test Print" | Aprender com peça pequena | Bom modelo de **teste de calibração** de cor por altura (a fazer) |
| 10 | **Nome ou texto personalizado** (tigela com nome, chaveiros) | Visto e título "Personalized ... Pet Bowl", "Dog's Name" | Texto em relevo ou em outra cor | Possível; fonte só de licença aberta |

## O que isto muda no projeto (propostas, sem alterar as skills ainda)
- **Critério "antes de converter"**: uma imagem serve a duas cores quando é gráfica (poucas formas, traços uniformes). Ilustração com muitos detalhes precisa de simplificação manual.
- **Teste de calibração de cor por altura**: uma placa pequena com traços de larguras 0,4 a 1,2 mm e relevos de 0,4 a 1,2 mm, feita quando a impressora existir, para trocar valores provisórios por medidos (inspirada nos testes Benchy 2 cores).
- **Preferir arte por cima de uma base** (técnicas 1 e 2) a encaixes com várias peças pequenas.
- **Registrar no acervo** o que cada peça fez de diferente antes de modelar, usando a [[Ficha de estudo de referência]].

## Limites
- As 220 imagens têm **classificação de cor pela busca** (hipótese): parte das "uma cor" mostra várias cores (peças de cores diferentes) e parte das "multicolor" está em uma cor. A conferência modelo a modelo não foi feita.
- Os títulos são das páginas de origem; a técnica real de cada modelo só se confirma abrindo o modelo e a descrição do autor (não foi feito para todos).
- Espessuras e alturas citadas acima vêm do projeto (provisórias) e não das referências.
- Imagens de terceiros: uso pessoal, só para estudo, sem redistribuição.

## Aprofundamento (26/09/2026)
Análise por família de técnica, ganho com as imagens, comparativo antes e agora, plano de evolução e material para o ebook: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]].

## Confirmado em arquivo (26/09/2026)
Seis 3MF de domínio público foram lidos por completo: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]]. As técnicas 3 (peças separadas) e 4 e 1 (cor por volumes com filamento próprio) têm agora exemplo em arquivo; a técnica 1 por **pausa de camada** continua só por descrição.
