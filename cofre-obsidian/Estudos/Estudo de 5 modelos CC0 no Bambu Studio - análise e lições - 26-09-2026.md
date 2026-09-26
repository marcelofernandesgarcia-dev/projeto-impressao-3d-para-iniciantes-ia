---
tags: [impressao-3d, estudo, modelo-cc0, 3mf, ebook]
criado: 2026-09-26
status: proposta
tipo: estudo
data: 2026-09-26
resumo: "Síntese do estudo de 5 modelos de domínio público (CC0) mais o exemplo do usuário, abertos no Bambu Studio e lidos por completo (3MF), com comparativo, achados, lições e efeito no plano."
fonte: "6 arquivos 3MF do MakerWorld baixados pelo Bambu Studio com autorização do usuário em 26/09/2026; leitura por scripts/estudar_3mf.py; fatiamento no Bambu Studio para a A1 mini"
---
# Estudo de 5 modelos CC0 no Bambu Studio: análise e lições
Índice: [[Impressão 3D com IA - MOC]] · Plano: [[Estudo de técnicas nas referências - análise, comparativo e plano de evolução - 26-09-2026]] · Mapa: [[Mapa de técnicas de cor e relevo]] · Acervo: [[Referências web - índice]]

**Status: proposta.** Nada foi impresso. **Fato** = está no arquivo, na página ou no fatiador; **hipótese** = inferência a confirmar. Pedido do usuário em 26/09/2026: escolher 5 modelos gratuitos de domínio público, abri-los no Bambu Studio e estudar todas as configurações. Ele já tinha aberto um sexto, o exemplo.

## 1. Como foi feito
1. **Escolha:** filtro "Public Domain" do MakerWorld (URL com `licenses=CC0`) e conferência da licença na página de cada candidato. O MakerWorld também tem filtro **Apenas uma cor** e **Somente multicolorido** (`multiColor=false` ou `true`), que corrige a classificação de cor do acervo web.
2. **Abertura:** dentro do Bambu Studio, em Modelos Online, com a A1 mini no filtro, "Baixar e abrir". Cada 3MF foi copiado **intacto** para a pasta de originais antes de qualquer salvamento.
3. **Leitura completa** do 3MF por `scripts/estudar_3mf.py` (licença, autor, objetos, volumes, placas, escalas, filamentos, código por camada, malhas, 368 a 502 parâmetros por arquivo), com 6 testes.
4. **Fatiamento na A1 mini** dentro do aplicativo e salvamento de um projeto por modelo, em `_modelos_3mf\projetos_a1mini`.
5. **Fichas** por modelo: [[Ficha 3MF 00 - Bulldog francês chaveiro]], [[Ficha 3MF 01 - Little Cute Cat sem AMS multipeças]], [[Ficha 3MF 02 - Chaveiro Class of 2026]], [[Ficha 3MF 03 - Tubarão articulado chaveiro]], [[Ficha 3MF 04 - Estojo com trava de encaixe]], [[Ficha 3MF 05 - Litofania curva Dia dos Namorados]].

## 2. Comparativo
| # | Modelo | Cor | Triângulos | Caixa (mm) | Perfil do autor | Impressora do arquivo | Suporte | Na A1 mini |
|---|---|---|---|---|---|---|---|---|
| 0 | Bulldog francês (Mityu23) | 1 cor | 177.362 | 23,4 x 38,8 x 39,2 (x1,1) | 0,16 mm, 2 paredes, 15% gyroid | P1P | árvore, limite 1° | não fatiado |
| 1 | Little Cute Cat (Print3DPro.pl) | corpo + 2 detalhes em placa própria | 443.102 + 2 x cerca de 6 mil | 42,3 x 58,0 x 25,4 | 0,20 mm, 2, 15% grid | P1S | só sobre a mesa (por objeto) | 7,73 g, 23 min 55 s + 1 min 31 s |
| 2 | Class of 2026 (Prince Prints) | 3 cores por volumes | 75.752 + 92.408 | 100 x 107 x 1,0 e 100 x 112 x 2,4 (escalas 0,45 a 0,63) | 0,16 mm, 2, 15% gyroid | H2D | nenhum | 7,33 g (47% descarte), 26 min 21 s, 6 trocas |
| 3 | Tubarão articulado (jdbjosh) | 1 cor, print-in-place | 7.920 | 106,4 x 38,9 x 6,4 | 0,20 mm, 2, 15% grid | A1 mini | nenhum | 7,21 g, 28 min 27 s |
| 4 | Estojo com trava (PepaHurka) | corpo + 2 travas em placas | 3.318 + 3.844 + 2 x 236 | 143,4 x 107 x 40,15 | 0,20 mm, 3, 15% gyroid | P1S | nenhum | 104,85 g, cerca de 3 h 20 min |
| 5 | Litofania curva (Rich C) | 1 cor | 322.518 | 154,3 x 42,4 x 125 | 0,16 mm, 2, 100% zig-zag | P1S | nenhum | 88,77 g, 4 h 13 min |

## 3. Achados (fatos)
1. **Três estratégias de cor apareceram em arquivo**: (a) **peças em placas separadas** (gato, estojo); (b) **volumes por filamento no mesmo objeto** (Class of 2026, que exige AMS ou dois bicos); (c) **uma cor** (bulldog, tubarão, litofania).
2. **Custo da cor medido:** no Class of 2026, **47% do filamento vira descarga e torre** (3,44 g de 7,33 g), com 6 trocas para uma peça de 3,9 g. O gato, com detalhe separado, tem descarte zero.
3. **A altura do relevo pode ser ajustada à parte**: no Class of 2026 a escala em Z (0,588) difere da escala em XY (0,45). A peça final tem cerca de 2 mm de altura.
4. **Nenhum dos 6 arquivos tem código de troca ou pausa por camada.** A pausa de camada, que o escudo do robozinho usa, **não foi exemplificada em arquivo**; só a descrição dos chaveiros Sharingan a cita.
5. **Padrões de configuração:** camada de 0,16 mm para detalhe, relevo, chaveiro e litofania; 0,20 mm para peça funcional, articulada ou multipeças; 2 paredes em decorativos e 3 em funcional; preenchimento de 15% (grid ou gyroid) e **100% só na litofania**.
6. **Trocar a impressora muda o tempo, não o peso:** a litofania passa de 3 h 41 min (P1S) para 4 h 13 min (A1 mini) com os mesmos 88,77 g. O tubarão, já da A1 mini, reproduz **exatamente** os 7,21 g do autor.
7. **Suporte por objeto:** o gato liga o suporte só no corpo e só sobre a mesa; o bulldog usa limite de 1° (suporte para quase tudo).
8. **A licença vem dentro do 3MF** (`License = CC0`), o que permite conferi-la por script antes de usar. O nome do autor no arquivo pode diferir do da página (gato).
9. **Ordem de grandeza dos triângulos:** de 236 (trava) a 443 mil (gato). Peça CAD é leve; escultura e litofania são pesadas. O OpenSCAD produz o primeiro tipo.
10. **Peça funcional custa caro em filamento e tempo:** o estojo de 143 mm consome 105 g e mais de 3 h; exige 6 parafusos M3 x 20 mm (descrição do autor).

## 4. O que isto confirma, corrige e deixa em aberto
| Ponto do estudo anterior | Situação agora |
|---|---|
| Cor sem AMS por peças separadas | **Confirmado em arquivo** (gato, estojo) |
| Cor por volumes/altura com AMS | **Confirmado em arquivo** (Class of 2026), com o custo medido |
| Pausa de camada como técnica de uma extrusora | **Em aberto**: só por descrição; falta um modelo CC0 com `custom_gcode_per_layer` |
| Tolerância de encaixe e trava | **Parcial**: o estojo confirma o uso, mas o desenho da trava não foi analisado |
| Litofania como relevo por imagem | **Confirmado o perfil** (0,16 mm, 100%); o conversor de imagem em altura não consta no arquivo |
| Classificação de cor do acervo web | **Corrigível** com o filtro de cor do MakerWorld |

## 5. Efeito no plano de evolução (E1 a E8)
- **E1:** 6 fichas prontas e com base em arquivo; as 21 fichas superficiais anteriores passam a ser opcionais.
- **E2 (cores discretas):** o Class of 2026 dá o **critério de custo**: medir número de trocas e fração de descarte de cada versão.
- **E4 (placa de teste):** usar o gato e o Class of 2026 como comparativo de custo de cor.
- **E1b concluído em 26/09/2026 (parte do modelo):** o chaveiro Steelers ([[Ficha 3MF 06 - Chaveiro Steelers (cor pintada nas faces)]]) usa **cor pintada nas faces**, não pausa; a Figura de anjo ([[Ficha 3MF 07 - Anjo com pausa de camada]]) traz a **pausa de camada real** (`M400 U1` em 2,4 mm) e foi fatiada para a A1 mini. Falta a segunda parte: refazer a classificação de cor do acervo web com o filtro do MakerWorld.
- **Nova melhoria da ferramenta:** confirmar a licença por script e listar o custo de cor (trocas, descarga) direto do fatiamento; hoje esse número vem do aplicativo.
- **Correção do acervo:** refazer a classificação de cor dos 132 registros do MakerWorld com o filtro de cor.

## 6. Lições candidatas para o ebook (a validar)
1. Abrir o 3MF e ler o perfil do autor antes de fatiar.
2. Trocar a impressora do arquivo para a sua e refatiar: o tempo muda, o peso não.
3. Medir o custo da cor no fatiador: descarga e torre podem passar de 40% do filamento.
4. Preferir detalhe pequeno em outra cor a dividir a peça inteira.
5. Ajustar a espessura do relevo em Z sem mexer em XY.
6. Ligar suporte só onde precisa (por objeto e só sobre a mesa).
7. Conferir a licença no arquivo (`License`) antes de usar um modelo.
8. Peça funcional na A1 mini: contar filamento, horas e ferragens antes de começar.

## 7. Limites
- Nada foi impresso; tudo do fatiador é estimativa da A1 mini.
- O bulldog não foi fatiado (era o seu exemplo).
- Não analisei a geometria de juntas, travas e folgas dos modelos; só suas configurações e estrutura.
- O nome de arquivo do 3MF e o autor registrado nele podem diferir da página do MakerWorld.
