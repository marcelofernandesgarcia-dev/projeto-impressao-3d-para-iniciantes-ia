---
tags: [impressao-3d, estudo, tecnicas, ebook]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Análise das técnicas de criação, estrutura, relevo e formas negativas nas referências do acervo web (uma cor e mais de uma cor), ganho com as imagens, comparativo antes e agora, plano de evolução e material para o ebook."
fonte: "leitura de descrições, etiquetas e comentários de 21 modelos do MakerWorld do acervo, títulos e miniaturas dos 220 registros, e o histórico do projeto no cofre e no repositório; pedido do usuário em 26/09/2026"
---
# Estudo de técnicas nas referências: análise, comparativo e plano de evolução
Índice: [[Impressão 3D com IA - MOC]] · Acervo: [[Referências web - índice]] · Mapa: [[Mapa de técnicas de cor e relevo]] · Ficha: [[Ficha de estudo de referência]] · Teste que motivou: [[Chaveiro robozinho - escudo preto e branco]] · Estudo anterior: [[Chaveiros em duas cores - análise de duas referências - 26-09-2026]]

**Status: proposta.** Nada foi impresso. Em cada afirmação, a origem está marcada: **[fonte]** = texto do autor do modelo ou comentário de quem imprimiu; **[visto]** = observado na imagem; **[hipótese]** = minha inferência, a confirmar. A impressora do usuário é de uma cor e sem AMS ([[Bambu Lab A1 mini - Restrições de projeto]]).

## 1. Resumo
1. O maior ganho não foi uma técnica nova isolada, e sim **ver como quem já imprimiu resolve os mesmos problemas** que o projeto enfrentou: cor sem AMS, peça pequena, encaixe justo, acabamento, tolerância.
2. **Cor sem AMS tem dois caminhos comprovados por quem publica**: pausa de troca de filamento na camada (Sharingan, testado numa Bambu P1S) e **peças separadas encaixadas** (suporte de fones, IronMan). O escudo do robozinho seguiu o primeiro.
3. **A arte só vira boa peça quando é reduzida a poucas cores discretas**: a litofania da Terra descartou o filamento CMYK porque a camada de cor mínima é limitada pelo bico (0,4 mm) e agrupou os pixels em 4 cores. É a mesma lição do robozinho: ilustração cheia de detalhes não serve como veio.
4. **Formas negativas** aparecem em quatro papéis: bolso para inserção, negativo como ferramenta, vazados decorativos e (armadilha) "peças negativas" do fatiador, que um autor eliminou por incompatibilidade entre softwares.
5. **Tolerância e orientação de impressão** são decididas por tentativa e comentário: encaixe "apertado de propósito", escala de 97% para girar, chanfros para o hinge não colar, peça de cabeça para baixo para melhorar a face.

## 2. O que foi analisado (método e limites)
- **Lido a fundo**: página de 21 modelos do MakerWorld do acervo (descrição, etiquetas, perfis de impressão e comentários).
- **Lido em superfície**: título, autor e miniatura dos 220 registros; alt de página do Pinterest.
- **Não feito**: abrir os demais modelos; confirmar a técnica real de cada um; conferir a cor modelo a modelo (a classificação do acervo vem do termo de busca); qualquer impressão.
- Modelos lidos (id e autor): 690230 suporte de fones multicolor (Yannick_YH); 1679200 chaveiros Sharingan (Fabio.L); 486690 caixa Deej (deigge); 2478285 IronMan multipartes (model lover); 659350 chaveiro Jeep (MagiikDesign); 431063 chaveiro apito turbo (DjangoCashflow); 1319845 Benchy 2 cores (3Designs); 2830971 pinguim balanço (Rayxa); 2371884 suporte de bolso print-in-place (Anycall); 2664895 junta esférica de encaixe (BasementLAB); 2515886 botão paramétrico (colinmd); 1988275 Gridfinity terminais (Cedricator); 1352999 cubo quebra-cabeça (MOSS 3D); 2116379 litofania da Terra 4 cores (FritzPeppone); 1290238 moldura de litofania (paetzy_27); 1228376 grade de ventilador favo (Weltraumpenner); 1160324 gabarito de raio de canto (pomguy); 1129196 brinquedos de gato print-in-place (LRB Design); 2593518 vaso canelado (3DVisuals).

## 3. Análise por família de técnica
### 3.1 Criação da cor
| Técnica | O que a fonte diz | Ganho |
|---|---|---|
| **Pausa de troca de filamento numa camada** | **[fonte]** Sharingan: "versão Não-AMS com troca de filamento via pausa (amigável para extrusora única, testado na Bambu P1S)"; PLA fosco, camada 0,2 mm, sem suporte, "efeito limpo de duas cores"; etiquetas incluem A1 e A1 mini. Jeep: comentários de quem imprimiu na **A1 mini** ("perfeita"), com 0,2 mm, 2 paredes, 15%; um comentário diz que a primeira metade sai preta e a segunda branca. | A técnica que o escudo usou já é praticada por outros e citada para a A1 mini. Continua a validar na nossa impressora. |
| **Peças separadas, coladas ou encaixadas** | **[fonte]** IronMan: "múltiplas partes, sem AMS, cola requerida", dois perfis (multipartes multicoloridas e sem AMS). Suporte de fones: corpo + inserções impressas à parte, "encaixam sem cola". Pinguim: versão de **uma placa** compatível com todas as impressoras "incluindo A1 mini", e painel AMS que "reduz o tempo de montagem e elimina peças pequenas". | Peça pequena solta é problema conhecido; a solução do autor foi reduzir a peças pequenas. |
| **Poucas cores discretas por agrupamento de pixels** | **[fonte]** Terra: tentativa com filamento CMYK "impraticável" porque a camada de cor mínima "é limitada pelo diâmetro do bico (geralmente 0,4 mm)"; alternativa de 4 cores (azul, verde, marrom-areia, branco) por agrupamento de imagem a partir de dados da NASA. | Método para transformar ilustração em camadas: reduzir a N cores e extrudar cada uma. Aplica-se ao nosso `arte_extrudada` e ao robô. |
| **Custo da cor** | **[fonte]** Benchy 2 cores: "usa um pouco de desperdício"; comentários citam "quantidade de desperdício absurda" com AMS; turbo: "muito descarte de filamento com o AMS". | Troca por pausa não gera a torre de purga do AMS. Para cor, o custo é tempo e atenção, não filamento. |
| **Bobina multicolor** | **[hipótese]** quebra-cabeças e peças em arco-íris no Pinterest; não confirmado modelo a modelo. | Opção fora do desenho. |

### 3.2 Estrutura, formas negativas e encaixes
| Técnica | Evidência | Ganho |
|---|---|---|
| **Bolso/ranhura para inserção** (negativo funcional) | **[fonte]** Deej: "a caixa principal tem um pequeno bolso para a placa de ícones"; suporte de fones: alinhar a inserção na ranhura, "encaixe firme… proposital"; moldura de litofania: placa de luz e litofania entram por baixo, tampa empurrada, "pode ser um pouco apertado". | Base do que já fizemos (bolso do escudo em duas etapas), com registro de tolerância real. |
| **Negativo como ferramenta** | **[fonte]** grade favo: um usuário usou o .scad "para criar um negativo para minha tampa ventilada". | O mesmo parâmetro serve à peça e ao seu molde de corte. |
| **"Peças negativas" do fatiador** | **[fonte]** pinguim: "eliminadas todas as peças negativas modelando os furos diretamente… melhor compatibilidade entre fatiadores". | **Regra útil**: furos e vazados na própria geometria, sem depender de volume negativo do fatiador. Nosso projeto já modela furos no OpenSCAD. |
| **Vazados decorativos** (favo, voronoi, ondas) | **[fonte]** grade favo com biblioteca de favos, tamanhos padrão de ventilador (40 a 200 mm). **[visto]** grades e porta-incensos com padrão vazado. | Padrões repetíveis por biblioteca; cuidado com parede mínima. |
| **Mecanismos que travam sem parafuso** | **[fonte]** junta esférica com colar roscado; turbo: base "travada na carcaça usando uma moeda comum", rotor móvel, usuário reduziu a turbina para **97%** para girar; gabarito: "suportes laterais encaixáveis… elimina grampos". | Folga por tipo de encaixe é decisão de projeto; o projeto já tem tabela provisória (press, close, slide, loose). |
| **Print-in-place (dobradiça)** | **[fonte]** suporte de bolso: "as partes possuem chanfros simétricos… para evitar aderência excessiva… impedindo a abertura"; "após imprimir, mover lentamente as dobradiças". Gatos: sem suporte, borda para aderência; "não diminua o tamanho" (risco de sufocamento) e só PLA, PETG e TPU. | Chanfro no vão evita fusão; escala e material têm limite de segurança. |
| **Tolerância que varia** | **[fonte]** junta esférica: usuário relatou 2 de 3 peças "muito apertadas"; Deej: "se apertar, aumente 1 a 2%"; moldura: "criei um perfil mais largo" para placas de 2 mm. | Tolerância deve ser **parâmetro com perfis**, não valor fixo. |
| **Modularidade em grade** | **[fonte]** Gridfinity: "caixas combináveis", "rotuláveis ou classificáveis por cor". | Sistema de módulos com unidade fixa; útil para organizadores. |

### 3.3 Relevo, forma e acabamento
| Técnica | Evidência | Ganho |
|---|---|---|
| **Uma cor com forma ou textura** | **[fonte]** vaso canelado: "sulcos verticais… sem suportes", "ótimos resultados na A1 Mini", melhor em filamento fosco, "pode ser ampliado ou reduzido sem perder detalhes". | Bom exercício de relevo sem exigir cor. |
| **Marca e pegada no botão** | **[fonte]** botão paramétrico: textura da pegada, linha ou ponto indicador, furo de parafuso de fixação, eixo em D. | Detalhes funcionais como parâmetros. |
| **Orientação para o acabamento** | **[fonte]** botão "pré-orientado de cabeça para baixo para o melhor acabamento na face superior"; Deej: placa superior de cabeça para baixo "para aproveitar o efeito da placa", mas cantos arredondados fazem a peça empenar; pinguim: barriga a **45°** para reduzir linhas de camada. | A face que encosta na mesa sai lisa: decidir qual face é a vista. O projeto já tem a regra da face voltada para a mesa. |
| **Personalização por SVG e parâmetros** | **[fonte]** Deej aceita SVG de 256 x 256 px no .scad; exporta 3MF; ao abrir no Bambu Studio responder **"Sim"** para manter a altura z das peças; grade favo e botão são OpenSCAD personalizável. | Confirma o nosso fluxo (SVG por camada + OpenSCAD) e revela o detalhe do 3MF com alturas. |

### 3.4 Litofania (relevo como imagem)
- **[fonte]** moldura para litofania: imagem de até 120 x 160 mm e 5 mm de espessura máxima; luz por trás; a versão colorida da Terra usa 4 cores por agrupamento. **[hipótese]** litofania simples de uma cor é um bom exercício de relevo de altura variável (mapa de altura a partir de imagem); confirmar o recurso de leitura de imagem do OpenSCAD instalado.

## 4. Ganho com as imagens
| # | Ganho | Onde aparece | Efeito no projeto |
|---|---|---|---|
| 1 | Confirmação de que a **pausa de camada** é prática corrente para uma extrusora | Sharingan, Jeep | Vale seguir o caminho B; falta validar na nossa impressora |
| 2 | Método **reduzir a poucas cores** | Litofania da Terra | Corrige a causa do robozinho "longe do esperado" |
| 3 | **Peças pequenas soltas são um custo**; autores as eliminam | Pinguim, headphones | Evitar peças soltas como as do primeiro exercício de duas etapas |
| 4 | **Negativos na geometria**, sem volume negativo do fatiador | Pinguim | Manter furos e vazados no OpenSCAD |
| 5 | **Tolerância como parâmetro com perfis** | Junta, Deej, moldura | Criar perfis de folga por impressora e material |
| 6 | **Orientação decide o acabamento** | Botão, Deej, pinguim | Decidir a face vista antes de modelar |
| 7 | **3MF preserva altura z das peças** (responder "Sim") | Deej | Alternativa para montar cor por altura no Bambu Studio |
| 8 | **Chanfro e escala têm papel funcional** | Suporte de bolso, turbo, gatos | Registrar regras de chanfro, escala mínima e segurança |
| 9 | O que é **visualmente memorável** costuma ser gráfico e simples | Escudo SUA LOGO AQUI, LÓTUS, Jeep | Critério "antes de converter" da ficha |
| 10 | **Modularidade** organiza famílias de peças | Gridfinity | Base para uma futura família de organizadores |

## 5. Como as imagens entram na curva de aprendizagem
| Nível | Foco | Técnica das referências | Exercício sugerido (sem impressora, até fatiar) | Critério de aceite |
|---|---|---|---|---|
| 0 | Ler referência | Ficha de estudo | Preencher fichas dos 21 modelos lidos | Ficha completa, hipóteses marcadas |
| 1 | Forma e relevo em uma cor | Nervuras, textura, vazado, face vista | Vaso canelado paramétrico; grade de favo | Ciclo aprovado, parede mínima respeitada |
| 2 | Cor por altura | Pausa de camada, filete, arte por cima | Placa de teste com relevos e linhas de 0,4 a 1,2 mm | Fatiada com pausa; valores anotados como provisórios |
| 3 | Cor por poucas cores | Agrupamento de pixels em N cores | Ferramenta que reduz uma imagem a 2 a 4 cores e gera SVGs por camada | Camadas contidas umas nas outras; sem peça solta |
| 4 | Negativos e encaixes | Bolso, inserção, snap, colar, dobradiça | Suporte com inserção trocável; dobradiça com chanfro | Sem interferência; folga por tipo de encaixe |
| 5 | Mecanismo e modularidade | Trava por moeda, junta, Gridfinity | Junta esférica; caixa em grade | Montado sem interferência no conjunto |
| 6 | Validação física | Tolerâncias e cor reais | Imprimir as placas de teste (quando houver impressora) | Valores medidos substituem os provisórios |

## 6. Comparativo: antes e agora
"Antes" vem do repositório e do cofre em 26/09/2026. "Agora" separa **entendimento** (o que as referências mostram) do que já **existe no projeto** e do que **falta construir**.

| Capacidade | Antes das imagens | Agora | Situação |
|---|---|---|---|
| Modelar por código com parâmetros | OpenSCAD paramétrico, ciclo de verificação e biblioteca (argola, arte extrudada, encaixe, furos, moldura, base de standee, texto) | Igual; agora com exemplos de parametrização (favo, botão, Deej) | Existe |
| Cor sem AMS | "Pausa de camada a validar" e peças por cor | Prática documentada por outros para uma extrusora; método de reduzir a poucas cores | Entendido; pausa **testada só no fatiador** |
| Transformar imagem em peça | Extração automática de contorno, que falhou; marcação manual funcionou | Reduzir a N cores por agrupamento, como a litofania da Terra | **A construir** (ferramenta de agrupamento) |
| Formas negativas | Bolso do escudo em duas etapas; furos e escareados | Quatro papéis (bolso, ferramenta, vazado, peça negativa do fatiador) e regra de modelar o furo direto | Entendido; regras a validar |
| Encaixes | Pino e soquete; tabela de folgas provisória | Snap, colar roscado, trava por moeda, dobradiça com chanfro; tolerância por perfil | **A construir** módulos novos; folgas a medir |
| Relevo | Texto em relevo, moldura, arte em degraus | Nervuras, textura de pegada, indicador, litofania | Parte existe; nervuras e litofania a construir |
| Acabamento | Regra da face voltada para a mesa | Orientação decide o acabamento (botão, Deej, pinguim) | Existe a regra; a ampliar |
| Critério para escolher a imagem | Nenhum (o robô foi feito antes de estudar) | Gráfica × ilustração; poucas cores; sem peça solta | **Critério proposto**, a levar à skill após validação |
| Acervo de estudo | Duas referências arquivadas | 220 imagens, 22 temas, ficha e mapa | Feito |
| Tolerâncias reais | Nenhuma medida (sem impressora) | Relatos de tolerância de terceiros (1 a 2%, 97%, perfis) como ponto de partida | **Só medindo** peça impressa |
| Validação física | Nenhuma | Nenhuma | Depende da impressora |

**Leitura honesta:** o ganho agora é de **repertório e método**. O que o projeto **consegue produzir de novo** ainda depende de construir módulos e ferramentas listados no plano e, para tolerância e cor, de imprimir.

## 7. Plano de evolução
| Etapa | Objetivo | Entregas | Verificação | Depende de |
|---|---|---|---|---|
| E1 | Fichas dos modelos lidos | 21 fichas curtas no cofre (fatos, hipóteses, técnica) | Cofre sem erro; hipóteses marcadas | Aprovação do usuário |
| E2 | Ferramenta de cores discretas | Script que reduz imagem a N cores e gera SVGs por camada contidos entre si, com teste | Testes unitários; camadas sem peça solta e sem balanço | E1 |
| E3 | Módulos de biblioteca | `arte por altura`, `filete`, `bolso e inserção`, `snap`, `dobradiça com chanfro`, `nervuras` | Cada módulo com teste, um caso de borda e um de erro | E1 |
| E4 | Placa de teste de cor por altura | Placa com relevos e linhas de 0,4 a 1,2 mm, fatiada com pausa | Ciclo e fatiamento; valores anotados como provisórios | E3 |
| E5 | Exercícios por nível | Peças pequenas dos níveis 1 a 5, uma por técnica | Ciclo aprovado; apresentação nos programas; prancha | E2 e E3 |
| E6 | Chaveiro do robô v3 | Robô reduzido a 2 ou 3 cores, sem peça solta, com moldura | Prancha contra as referências; checklist com o usuário | E2 |
| E7 | Validação física | Impressão das placas e medição de folgas e linha mínima | Valores medidos no lugar dos provisórios | Impressora |
| E8 | Skills e ebook | Levar critérios e regras validados às skills e ao ebook | Diff aprovado; testes | Validação do usuário |

Cada etapa segue o protocolo do projeto: plano antes de alterar arquivos, cofre como memória, ciclo de verificação, e nada de medida sem fonte.

## 8. Material para o ebook
**Capítulo proposto**: "Estudar referências antes de modelar: técnicas de cor, relevo e encaixe" (novo capítulo 16 em `ebook/capitulos.json`).
- **Seções**: por que estudar antes (o caso do robozinho); como montar um acervo com direitos e limites; a ficha de estudo; famílias de técnica (cor, negativos e encaixes, relevo e acabamento, litofania); comparativo antes e agora; plano de evolução; armadilhas.
- **Lições candidatas** (a validar pelo usuário antes de entrar no banco): (1) estudar referências antes de modelar; (2) reduzir a imagem a poucas cores antes de extrudar; (3) preferir arte por cima de uma base a peças soltas; (4) modelar furos na geometria, sem depender de volume negativo do fatiador; (5) tolerância como parâmetro com perfis, com ajuste de 1 a 2% relatado por autores; (6) decidir a face vista antes de decidir a orientação; (7) chanfro no vão de dobradiça print-in-place; (8) segurança: não reduzir brinquedos de animais.
- **Erros e correções já vividos** (para o banco de erros): extração automática de contorno de ilustração fotográfica (manchas e estilhaçamento do branco); aro da viseira encostado deixou tira fina e quebrada; pré-visualização do Bambu com um filamento pinta tudo da mesma cor.
- **Figuras e tabelas**: tabela das técnicas; comparativo antes e agora; níveis da curva de aprendizagem; **imagens de terceiros ficam fora do ebook**: usar descrição e link. Para ilustrar, usar as pranchas do próprio projeto.
- **Direitos**: acervo é de terceiros, só consulta; qualquer publicação exige decisão à parte do usuário.

## 9. Limites e hipóteses
- A análise sustenta-se em 21 páginas lidas e nos títulos e miniaturas do restante; a técnica real de cada modelo só se confirma abrindo a fonte.
- Relatos de tolerância vêm de comentários de terceiros e não valem para a impressora do usuário.
- Litofania: o recurso de leitura de imagem do OpenSCAD instalado ainda não foi conferido.
- Nada aqui altera as skills; as propostas só entram depois da validação.

## Atualização de 26/09/2026: estudo de 6 modelos CC0 em arquivo
O plano E1 a E8 foi aprovado e o usuário pediu o estudo completo de modelos de domínio público abertos no Bambu Studio. Resultado, achados, comparativo e efeito no plano: [[Estudo de 5 modelos CC0 no Bambu Studio - análise e lições - 26-09-2026]]. Confirmado em arquivo: cor por peças em placas separadas e cor por volumes com filamento próprio (com custo de 47% em descarte medido no fatiador). **Em aberto:** a pausa de camada não aparece em nenhum dos 6 arquivos.
