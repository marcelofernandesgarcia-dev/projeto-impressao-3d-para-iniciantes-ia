# Técnicas de design (aprendidas no letreiro FAMÍLIA, 26/09/2026)

Cada técnica tem o exemplo funcionando em `modelos/letreiro_familia_v3_alternativas.scad`. Uso: consultar antes de modelar
uma peça decorativa; complementa `criterios-de-design.md` (o que perguntar) com **como fazer** no OpenSCAD.

| Necessidade | Técnica | Exemplo no arquivo | Cuidado |
|---|---|---|---|
| Letra com peso e acabamento, sem `minkowski` | chanfro na frente por degraus: `extrude_chanfrado(d, c)` empilha 3 camadas com `offset(delta)` decrescente | módulo `extrude_chanfrado` | chanfro pequeno (1 a 1,5 mm); degraus finos seguem a regra de parede mínima |
| Superfície bombeada (coração, vidro) | perfil de quarto de círculo por fatias: `bombeado(d, r)`, 10 fatias com recuo `r - sqrt(r² - (r - z)²)` | módulo `bombeado` | fatias deixam degraus visíveis no render; na impressão de 0,2 mm somem; aumentar `n` se preciso |
| Ligação das letras sem faixa visível | **espiga** sob a linha de base (fica dentro da base): as letras se unem por baixo | `palavra_peca` e a fenda em `base` | fenda com folga pequena; base e espiga precisam de altura suficiente sob a fenda |
| Forma reconhecível (coração inteiro) | montar a forma de dois círculos e um quadrado a 45° e **escalar** à largura e altura pedidas; nunca cortar a ponta | módulo `coracao_2d(w, h)` | proporção do rascunho e da imagem divergem: declarar qual foi usada |
| Coração oco com luz | casca por `offset(delta = -parede)`, frente bombeada e aberta atrás | alternativa B | parede frontal mínima de 1,2 mm; luz e espessura a testar impressa |
| Nomes em relevo sobre superfície curva | extrusão do texto atravessando a superfície (começa antes do ponto mais alto) | `nomes_peca`, alternativa A | relevo de 1,6 mm; peça de outra cor, colada |
| Nomes gravados e preenchidos | inserção em outra cor que começa **antes** da face (`z = -0,05`) para não haver faces coincidentes | alternativa C | faces coplanares causam ruído no render e falhas no fatiador |
| Impressora de uma cor | cada cor é uma peça; só preto e vermelho: texto claro sobre placa escura precisa **usar a outra cor** (nomes vermelhos sobre placa preta) | alternativa B | texto preto sobre base preta não se lê |
| Acento limpo | barra inclinada de pontas redondas (`hull` de dois círculos), peça separada e colada | `acento_2d` | não misturar com a letra (fica fina demais) |
| Comparar com a referência | renderizar na **mesma vista**: `openscad --camera=cx,cy,cz,rx,ry,rz,dist --projection=p --imgsize=1280,960 -o x.png arquivo.scad`; a prancha comparativa gera **HTML** (`--saida arquivo.html`) | comandos em `stl/alternativas` (local) | a saída da prancha é HTML, não PNG |
| Cores no render | `color([r,g,b,alfa])` por peça, só para preview; o STL de cada peça é gerado sem cor pela `parte` | bloco de saída | translucidez só existe no preview |

## Aprendizados de processo ligados às técnicas
- Ciclo verde não é design bom: aplicar `criterios-de-design.md` e o portão 6b antes de apresentar.
- Gerar **2 ou 3 alternativas** baratas (parâmetro `alt`) e compará-las na mesma vista é mais rápido e mais claro para o usuário do que refinar uma só.
- Usar os programas para mostrar as etapas ensina o usuário: abra o modelo no OpenSCAD e narre.

## Orientação de impressão e curvas (Guia Mestre, Fase 2)
- **Raio na mesa vira problema:** a superfície bombeada de `bombeado()` (alternativas do coração) ficaria virada para a mesa se a peça fosse impressa com a frente para baixo, contra a regra do chanfro de 45° nas arestas voltadas para a mesa. Ao decidir como a peça deita, confirme antes qual face vai para baixo e, se for a curva, troque por chanfro, vire a peça ou aceite suporte.
- **Furo horizontal:** use `furo_gota()` (lib/furos.scad) em vez de círculo quando o eixo é horizontal.
- **Folgas:** escolha pelo tipo de encaixe com `folga_do_tipo()`.

