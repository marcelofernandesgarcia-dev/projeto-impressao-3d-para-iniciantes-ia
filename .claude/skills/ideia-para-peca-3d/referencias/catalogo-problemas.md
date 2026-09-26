# Catálogo de problemas de design

Cada linha é um problema já vivido neste projeto. **Acrescente** um item sempre que surgir problema novo (sintoma, causa, solução, onde aconteceu). Soluções marcadas *(a validar)* são hipóteses de vídeos, ainda sem teste nosso.

| Sintoma | Causa | Solução | Onde |
|---|---|---|---|
| Letras do texto não se fundem em uma peça só | O espaçamento não fecha o vão entre as letras | Faixa fina na linha de base (recortada pelo próprio texto dilatado, para não depender da largura); apertar o espaçamento só até onde a leitura aguenta | `letreiro_familia` |
| Acento (Í) fica solto | O acento é uma ilha separada da letra | Desenhar o acento à parte, começando dentro da letra; nunca usar o glifo acentuado junto com o desenhado | `letreiro_familia` |
| Fechamento das letras empasta o desenho | Fechamento global com raio grande | Fechamento localizado só na região do problema, ou solução geométrica direta | `letreiro_papai_v2` |
| Letreiro tomba em pé | Centro de massa alto e base rasa | Aprofundar a peça que apoia (palavra), ou base redonda como peça extra *(a decidir)* | `letreiro_papai_v2`, `letreiro_familia` |
| Camada de cima flutua ao gerar sozinha | A parte mantém a posição de montagem | Cada camada de cor sai apoiada em z = 0; só a vista montada fica empilhada | `arte_exemplo` |
| Balanço acima de 45° | Curva ou saliência sem apoio | Chanfro em vez de arredondado na base; girar a peça; parte com a face da frente para cima *(chanfro: vídeo, a validar)* | vídeo 3 |
| Cores sem AMS | A impressora troca de filamento só à mão | Uma peça por cor com encaixe e folga; ou pausa de camada para camadas empilhadas *(a validar)* | Fase 4c |
| Nomes estouram o coração | Texto largo demais para o lóbulo | Conferir o texto contra o círculo do lóbulo; reduzir o corpo da letra antes de ampliar o coração; testar com os nomes reais | `letreiro_familia` |
| Espinha esconde a primeira letra | A barra vertical encosta na letra | Deslocar a espinha para a esquerda da primeira letra | `letreiro_familia` |
| Conjunto de parâmetros ignorado em silêncio | `-P` do OpenSCAD só aplica valores literais | Usar `-D nome=valor` (o ciclo já faz) | `ciclo.py` |
| Texto lido errado na vista de cima | Sem sombra, letras unidas perdem a forma | Decidir com vista inclinada e iluminada | `letreiro_papai` |
| Peça grande demais para a mesa | Todas as partes em uma linha | Empilhar, reduzir a escala ou dividir em peças; o ciclo reprova acima de 180 mm | `C_uma_linha` |
| Detalhe menor que o bico | Traço fino demais | Traço e parede mínimos (1,2 mm; 0,8 mm na camada de cor); nada abaixo do diâmetro do bico de 0,4 mm | vídeo 2 |
| Referência de IA com texto errado ou impossível de imprimir | Geradores de imagem erram letras, acentos e nomes | Texto sempre por fonte; a imagem só dá o estilo e a composição | Gemini |
| Suporte não prende o celular | Função de reter não foi requisito nem foi modelada | Requisito verificável e varredura do componente em 6 direções; garras com balanço a 45° | `suporte_celular_moto` |
| Cinta do guidão passa sob o celular | Percurso de componente auxiliar não foi modelado | Maquete da cinta na cena; canal raso na placa | `suporte_celular_moto` |
| Parede curta para a capa | Peça checada sem o componente real | Catálogo de componentes e comparação dimensão a dimensão | `suporte_celular_moto` |
| Medida implausível aceita (450 mm, 250 mm) | Sem faixa plausível nem confirmação de unidade | Faixas parametrizadas e confirmação explícita fora da faixa | `suporte_celular_moto` |
| Rascunho apresentado como aprovado | Sem rótulo de maturidade | `params/<modelo>.meta.json` (M0 a M5, C0 a C3); o ciclo barra o rótulo de produto | `suporte_celular_moto` |
| Verificação espacial 'livre em tudo' por erro silencioso | Cena falhou e a falta de arquivo foi lida como sem colisão | Cena vazia é falha; sentinelas de sentido conhecido | varredura de retenção |
| Design abaixo do esperado com todas as verificações verdes | Etapas de alternativas e de comparação com a referência foram puladas; dimensões vieram de estimativa de foto | Portão 6b, critérios de design e bloco `fidelidade` exigido no meta para M3 ou acima | `letreiro_familia_v2` |
| Coração sem volume, cortado na base, com nomes fora dele | Forma reduzida a bandeja achatada por facilidade de impressão e da luz; referência tem coração cheio e nomes dentro | Declarar ao usuário a troca entre fidelidade e impressão; modelar volume com `hull` de esferas ou `rotate_extrude`; nomes na superfície do coração | `letreiro_familia_v2` |
| Faixa de ligação e fendas da base ficam visíveis como degrau | Encaixe pensado só para montar, sem desenho da aparência | Esconder a ligação ou desenhá-la como placa ou plinto; fenda com moldura | `letreiro_familia_v2` |
| Nomes em letra estreita com sublinhado e espinha | Solução de conectividade da v1 repetida sem revisar o estilo pedido (cursiva, dentro do coração) | Perguntar o estilo; para nomes em relevo sobre o coração, peça separada de inserção | `letreiro_familia_v2` |
| Prancha comparativa gravada como .png não abre | O script gera página HTML; extensão errada gravada por mim | Usar `--saida arquivo.html`; o script agora recusa outra extensão | `prancha_comparativa.py` |
| Texto claro sobre placa escura impossível com duas cores | Só há preto e vermelho; texto preto sobre base preta não se lê | Usar a outra cor no relevo (nomes vermelhos sobre placa preta) | alternativa B do letreiro |
| Ruído e falha com inserção coplanar | Face do inserto coincide com a face da peça | Começar o inserto 0,05 mm antes da face | alternativa C do letreiro |
| Peça quebra ao remover o suporte (funil em PETG) | Parede de 1,6 mm com degrau reto de 90° exigiu suporte, e o PETG gruda no suporte | Parede de 2,0 mm e transição cônica inclinada, sem suporte (relato do notebook, informado; sem peça nossa) | funil PET do notebook |
| 3MF de outra origem abre só com a geometria | O Bambu Studio só lê configuração de 3MF que ele mesmo salvou | STL para geometria; 3MF salvo pelo Bambu Studio; um STL por placa para montar os projetos | `scripts/placas_3mf.py` |
| Confundir parede modelada com perímetros do fatiador | Duas grandezas com nomes parecidos | Parede modelada de 1,2 mm no `.scad`; perímetros escolhidos no fatiador pela função da peça | notebook Fronteiras |
