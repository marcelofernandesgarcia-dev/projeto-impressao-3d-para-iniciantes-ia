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
